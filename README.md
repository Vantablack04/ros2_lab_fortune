<p align="center">
  <img src="docs/media/turtlesim.gif" alt="Enregistrement réel : la tortue de turtlesim dessine un carré, puis le gestionnaire de tortues en fait apparaître deux autres, refuse un doublon et en supprime une" width="520">
</p>

<p align="center">
  <img alt="ROS 2 Jazzy" src="https://img.shields.io/badge/ROS%202-Jazzy-22314E?logo=ros&logoColor=white">
  <img alt="10 paquets" src="https://img.shields.io/badge/paquets-10-22d3ee">
  <img alt="colcon build" src="https://img.shields.io/badge/colcon%20build-10%2F10-22c55e">
  <img alt="Python" src="https://img.shields.io/badge/Python-rclpy-3776AB?logo=python&logoColor=white">
  <img alt="Licence MIT" src="https://img.shields.io/badge/licence-MIT-a855f7">
</p>

# Mon laboratoire ROS 2 : du premier publisher à une flotte de robots

C'est ici que j'ai appris ROS 2, un exercice après l'autre. Chaque paquet correspond à une notion que je voulais
vraiment comprendre : d'abord deux nœuds qui se parlent, puis des services, des paramètres, des actions qu'on peut
interrompre, des messages sur mesure… jusqu'à une petite flotte de trois robots simulés, supervisée depuis un
tableau de bord et arrêtable d'un seul ordre.

> L'animation ci-dessus n'est pas un montage : c'est l'écran de turtlesim enregistré pendant que `turtle_square`
> puis `turtle_manager_client` tournent.

## Le parcours, étape par étape

| Étape | Paquet | Ce que j'y ai appris |
|---|---|---|
| 1 | [`my_first_package`](src/my_first_package) | Publishers et subscribers, un ping-pong entre deux nœuds, un carré dessiné dans turtlesim |
| 2 | [`simple_interfaces`](src/simple_interfaces) · [`simple_params`](src/simple_params) | Mon premier message (`TemperatureReading`), des paramètres ROS 2 et des profils YAML chargés au lancement |
| 3 | [`service_practice`](src/service_practice) | Les services : calcul, gestion des tortues (`spawn`, `list`, `delete`), lecture de pose, arrêt d'urgence |
| 4 | [`custom_interfaces`](src/custom_interfaces) · [`robot_actions`](src/robot_actions) | Les actions : une recharge de batterie avec retour de progression, en quatre stratégies face à un nouvel objectif |
| 5 | [`my_robot_description`](src/my_robot_description) · [`robotics_sim_project`](src/robotics_sim_project) | Décrire un robot en URDF, le voir dans RViz, l'envoyer dans Gazebo |
| 6 | [`fleet_interfaces`](src/fleet_interfaces) · [`fleet_manager`](src/fleet_manager) | Tout assembler : une flotte multi-robots avec namespaces, supervision, tableau de bord et arrêt d'urgence |

## Le projet final : une flotte de trois robots

```mermaid
flowchart LR
  subgraph Robots["Robots simulés (un namespace chacun)"]
    A["robot_alpha<br/>éclaireur"]
    B["robot_beta<br/>transporteur"]
    G["robot_gamma<br/>nettoyeur"]
  end
  A & B & G -- "robot_status<br/>RobotStatus" --> M["fleet_monitor"]
  M -- "get_fleet_status<br/>GetFleetStatus" --> D["fleet_dashboard"]
  M -- "/fleet_command<br/>FleetCommand" --> A & B & G
  E["emergency_stop"] -- "/fleet_command<br/>stop, priorité 10" --> A & B & G
```

- Chaque robot est le même nœud `robot_simulator`, configuré par YAML : vitesse, consommation, seuils de batterie.
  L'éclaireur va vite (3,5 m/s), le transporteur porte lourd (1,5 m/s), le nettoyeur prend son temps (1 m/s).
- Les messages sur mesure décrivent tout l'état d'un robot (`RobotStatus` : pose, batterie, tâche, santé) et
  les ordres de flotte (`FleetCommand`), qu'on peut viser par identifiant ou par type de robot.
- Des profils `development`, `production` et `low_power_mode` changent le comportement de toute la flotte sans
  toucher au code.

Extrait réel d'une exécution, arrêt d'urgence compris :

```text
[robot_alpha.robot_simulator]: 🤖 Robot alpha (scout) initialized!
[robot_beta.robot_simulator]: 🤖 Robot beta (transporter) initialized!
[robot_gamma.robot_simulator]: 🤖 Robot gamma (cleaner) initialized!
[fleet_monitor]: 📊 Fleet: 3 robots | ✅ 3 operational | 🔧 0 on task | 🔌 0 charging | 🔋 90.7% avg battery
[emergency_stop]: 🚨 EMERGENCY STOP SENT TO ALL ROBOTS (3 abonné(s))
[robot_gamma.robot_simulator]: 🛑 Stopping all motion
[robot_beta.robot_simulator]: 🛑 Stopping all motion
[robot_alpha.robot_simulator]: 🛑 Stopping all motion
```

## Essayer

Prérequis : ROS 2 (testé sous Jazzy) et `colcon`.

```bash
git clone https://github.com/Vantablack04/ros2_lab_fortune.git
cd ros2_lab_fortune
rosdep install --from-paths src --ignore-src -y
colcon build
source install/setup.bash
```

La flotte complète, puis l'arrêt d'urgence depuis un second terminal :

```bash
ros2 launch fleet_manager multi_robot_fleet.launch.py
```

```bash
ros2 run fleet_manager emergency_stop
```

Le tableau de bord (pendant que la flotte tourne), et un robot seul avec un profil au choix :

```bash
ros2 run fleet_manager fleet_dashboard
```

```bash
ros2 launch fleet_manager single_robot.launch.py robot_type:=transporter
```

Les exercices turtlesim (lancer d'abord `ros2 run turtlesim turtlesim_node`) :

```bash
ros2 run my_first_package turtle_square
```

```bash
ros2 run service_practice turtle_manager_server
```

```bash
ros2 run service_practice turtle_manager_client
```

L'action de recharge, avec une batterie à amener à 80 % :

```bash
ros2 run robot_actions battery_charger
```

```bash
ros2 run robot_actions battery_client 80
```

Le robot à deux roues dans RViz : `ros2 launch my_robot_description display.launch.py`.
Le monde Gazebo de `robotics_sim_project` s'appuie sur `gazebo_ros` (Gazebo Classic), disponible sous Humble.

## Journal des corrections

Lors d'une relecture complète du dépôt (décembre 2026), tout a été recompilé et relancé. Ce qui a été corrigé :

- **L'arrêt d'urgence n'atteignait aucun robot.** Les robots vivent dans un namespace et écoutaient
  `/robot_alpha/fleet_command`, alors que les ordres partent sur `/fleet_command`. Ils écoutent maintenant le topic
  global, et `emergency_stop` attend que les robots soient découverts avant de publier.
- **Huit nœuds de `service_practice` étaient encore écrits pour ROS 1** (`rospy`). Ils sont portés en `rclpy`, et
  leurs services (`AddTwoInts`, `EmergencyStop`, `TurtleManager`, `TurtlePose`) sont définis dans `custom_interfaces`.
- **Le carré de turtlesim ne se refermait pas.** turtlesim arrête une tortue qui ne reçoit plus d'ordre pendant 1 s :
  la commande est maintenant republiée en continu, avec un virage calculé pour faire exactement 90°.
- **Deux paquets ne compilaient pas** : il manquait la configuration RViz de `my_robot_description`, et
  `robotics_sim_project` installait un dossier `meshes` inexistant.
- Ctrl+C arrête proprement tous les nœuds, et les `package.xml` sont complétés (descriptions, licence, dépendances).

Résultat : `colcon build` passe sur les 10 paquets, et chaque commande ci-dessus a été relancée, sauf celles qui
ouvrent RViz ou Gazebo.

## Licence

[MIT](LICENSE) · Fortune NGOMA, élève ingénieur en Robotique & Cobotique à l'UEMF ·
[Portfolio](https://vantablack04.github.io/portfolio/) ·
[LinkedIn](https://www.linkedin.com/in/fortune-ngoma-292124363)
