# harisaki_robot_ws

Ubuntu 26.04 LTS + **ROS 2 Lyrical** 向けの分散ロボット開発モノレポ（MiniPC x86_64 ＋ Raspberry Pi arm64 構成）です。

## 環境要件

- **OS**: Ubuntu 26.04 LTS (`x86_64` / `arm64`)
- **ROS 2**: ROS 2 Lyrical (`/opt/ros/lyrical`)
- **通信設定（共通）**:
  - `ROS_DOMAIN_ID=10`
  - `RMW_IMPLEMENTATION`: デフォルト（`rmw_fastrtps_cpp`）

## パッケージ構成（`src/`）

| パッケージ | ビルドタイプ | 役割 |
|---|---|---|
| `harisaki_common` | `ament_cmake` | 共通メッセージ（msg / srv / action）・共通設定 |
| `harisaki_description` | `ament_cmake` | ロボットモデル（URDF / xacro / メッシュ・launch・RViz2 設定） |
| `harisaki_minipc` | `ament_python` | MiniPC 側ノード（上位制御・可視化・シミュレーション） |
| `harisaki_pi` | `ament_python` | Raspberry Pi 側ノード（モーター・サーボ・センサー・カメラ等の実機制御） |

## ビルド手順

事前に ROS 2 環境を読み込んでください。

```bash
source /opt/ros/lyrical/setup.bash
```

### 全パッケージビルド（開発・検証時）

```bash
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

### MiniPC 向けビルド（x86_64）

```bash
cd ~/ros2_ws
colcon build --packages-select harisaki_common harisaki_description harisaki_minipc --symlink-install
source install/setup.bash
```

### Raspberry Pi 向けビルド（arm64）

```bash
cd ~/ros2_ws
colcon build --packages-select harisaki_common harisaki_pi --symlink-install
source install/setup.bash
```

## パッケージ確認

```bash
ros2 pkg list | grep harisaki
```

## ライセンス

Apache-2.0
