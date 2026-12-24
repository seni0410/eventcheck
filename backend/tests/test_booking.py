import os
import threading
from datetime import datetime, timezone
from pathlib import Path

import pytest
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models import Base, Event, TicketCategory, User
from app.repositories.tickets import AlreadyBookedError, SoldOutError, book_ticket

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
URL = os.getenv("TEST_DATABASE_URL", "")

#pytest outil qui lance les fct de test
#fixture préparation avant test
#engine le pont entre Python et la base 
@pytest.fixture
def engine():
    if "/eventcheck_test" not in URL:
        #Sécurité si URL n'est pas de la base test skip ne fait rien
        pytest.skip("TEST_DATABASE_URL doit viser eventcheck_test")
    
    #On vide les tables et on les reecrer , pour partie d'un feuille blanche sinon le deuxieme test va plenter user 0 existe deja 
    engine = create_engine(URL, pool_size=10)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


def prepare(engine, quota, nb_users):
    with Session(engine) as db:
        users = [
            User(email=f"u{i}@test.dz", password_hash="x", role="PARTICIPANT")
            for i in range(nb_users)
        ]
        db.add_all(users)
        #db.flush les envoie à bdd sans valider , pour obtenir leur id
        db.flush()
        event = Event(
            organizer_id=users[0].id,
            title="Hackathon",
            location="ESTIN",
            starts_at=datetime.now(timezone.utc),
        )
        db.add(event)
        db.flush()
        category = TicketCategory(event_id=event.id, name="Standard", quota=quota)
        db.add(category)
        #db.commit() enregistre pour de vrai. Sans lui, les autres sessions ne verraient pas ces données 
        db.commit()
        return [u.id for u in users], category.id


def test_derniere_place_un_seul_gagnant(engine):
    user_ids, category_id = prepare(engine, quota=1, nb_users=8)
    barrier = threading.Barrier(len(user_ids))
    results = []

    def reserver(user_id):
        with Session(engine) as db:
            barrier.wait()  # pour envoyer les 8 personnes à la fois , ce n'est pas un par un
            try:
                book_ticket(db, user_id, category_id)
                results.append("ok")
            except SoldOutError:
                results.append("complet")

    threads = [threading.Thread(target=reserver, args=(u,)) for u in user_ids]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
        #verifier que c'est vrai (les assert)
    assert results.count("ok") == 1
    assert results.count("complet") == 7
    with Session(engine) as db:
        assert db.get(TicketCategory, category_id).sold == 1


def test_un_seul_billet_par_evenement(engine):
    user_ids, category_id = prepare(engine, quota=5, nb_users=1)
    with Session(engine) as db:
        book_ticket(db, user_ids[0], category_id) #1 ere reserv
        with pytest.raises(AlreadyBookedError):
            book_ticket(db, user_ids[0], category_id) #2 eme reserv
            
        assert db.get(TicketCategory, category_id).sold == 1