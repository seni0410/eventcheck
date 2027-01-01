# Diagramme de cas d'utilisation

```mermaid
flowchart LR
  P["Participant"]
  O["Organisateur"]
  M["Open-Meteo (service externe)"]

  subgraph EventCheck
    UC1(["S'inscrire"])
    UC2(["Se connecter"])
    UC3(["Consulter les événements"])
    UC4(["Consulter la météo"])
    UC5(["Réserver un billet"])
    UC6(["Afficher son QR code"])
    UC7(["Créer et gérer ses événements"])
    UC8(["Gérer les catégories et quotas"])
    UC9(["Scanner un billet"])
    UC10(["Vérifier la signature du QR"])
  end

  P --- UC1 & UC2 & UC3 & UC5 & UC6
  O --- UC1 & UC2 & UC3 & UC7 & UC9
  UC7 -. include .-> UC8
  UC9 -. include .-> UC10
  UC4 -. extend .-> UC3
  UC4 --- M
```
