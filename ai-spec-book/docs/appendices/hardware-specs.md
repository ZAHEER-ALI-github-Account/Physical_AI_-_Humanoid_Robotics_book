# Hardware Specifications

Building a capable humanoid robot and the systems to control it requires a significant investment in specialized hardware. The hardware stack can be broken down into three main categories: the development workstation for simulation, the onboard compute for the robot's "brain," and the physical robot platform itself.

### 1. Development & Simulation Workstation

This is the primary computer where the digital twin is built, AI models are trained, and the control software is developed. The most critical component is a powerful, modern NVIDIA GPU.

-   **GPU (Graphics Processing Unit)**: The cornerstone of the workstation.
    -   **Minimum**: NVIDIA GeForce RTX 3080 (12GB VRAM).
    -   **Recommended**: NVIDIA GeForce RTX 4070 Ti (16GB VRAM) or higher.
    -   **Professional/Research**: NVIDIA RTX 6000 Ada Generation (48GB VRAM).
    -   *Rationale*: Simulators like NVIDIA Isaac Sim rely heavily on the GPU for both physics calculations (PhysX) and photorealistic rendering. Training reinforcement learning policies and computer vision models also requires significant VRAM and CUDA cores.

-   **CPU (Central Processing Unit)**:
    -   A modern multi-core processor is essential for compiling code, running the ROS 2 ecosystem, and general system responsiveness.
    -   **Recommended**: Intel Core i7-13700K or AMD Ryzen 7 7800X3D or higher.

-   **RAM (Random Access Memory)**:
    -   **Minimum**: 32 GB DDR4.
    -   **Recommended**: 64 GB DDR5.
    -   *Rationale*: Large, complex simulation environments and deep learning datasets can consume a large amount of system memory.

-   **Operating System**:
    -   **Required**: Ubuntu 22.04 LTS.
    -   *Rationale*: ROS 2 and the NVIDIA Isaac SDK are primarily developed and tested on Ubuntu. Using the recommended LTS version ensures maximum compatibility and stability.

### 2. Onboard / Edge AI Compute

This is the computer that physically resides on the robot, running the AI brain and controlling its actions in real-time. The primary choice here is the NVIDIA Jetson series.

-   **Edge AI Module**:
    -   **Entry-Level**: NVIDIA Jetson Orin Nano (8GB). Suitable for basic perception and navigation tasks.
    -   **Recommended**: NVIDIA Jetson AGX Orin (32GB or 64GB). This is the workhorse for modern autonomous robots, offering a powerful GPU and CPU in a compact, power-efficient form factor.
    -   *Rationale*: The Jetson platform is designed for running the same CUDA and TensorRT-accelerated AI models trained on the workstation, but in a low-power envelope suitable for a mobile robot.

-   **Microcontroller (for real-time control)**:
    -   Often, a separate real-time microcontroller (like a Teensy or an STM32-based board) is used to handle the lowest-level motor control and read simple sensor data. This offloads the hard real-time tasks from the main Linux-based Jetson module.

### 3. Sensors

The robot's ability to perceive the world is defined by its sensor suite.

-   **Depth Cameras**:
    -   **Standard**: Intel RealSense D435i or D455. These provide a color image, a depth image, and an integrated IMU, making them perfect for Visual-Inertial SLAM.
-   **LiDAR (Light Detection and Ranging)**:
    -   **2D LiDAR**: Provides a 360-degree scan of obstacles on a single plane, commonly used for basic navigation.
    -   **3D LiDAR**: (e.g., Ouster, Velodyne) Provides a full 3D point cloud of the environment. More expensive but offers much richer data for perception.
-   **IMU (Inertial Measurement Unit)**:
    -   Crucial for balance and estimating the robot's orientation (roll, pitch, yaw). Typically integrated into the robot's torso.
-   **Force-Torque Sensors**:
    -   Placed in the robot's wrists and feet, these sensors measure the forces and torques of interaction with the environment. They are essential for delicate manipulation tasks and for maintaining balance on uneven terrain.
-   **Microphones**:
    -   A microphone array is needed to capture user voice commands for the VLA pipeline.

### 4. Actuators and Motors

These are the "muscles" of the robot. For humanoids, high-performance servo motors are required.
-   **Proprioceptive Servos**: Modern robotic actuators (e.g., from Dynamixel or in custom-built humanoids) provide feedback on their own position, velocity, and sometimes torque. This proprioceptive feedback is critical for closed-loop control.

### 5. Power and Thermal Considerations

-   **Power**: Humanoid robots are power-hungry. A high-capacity Lithium-Polymer (LiPo) battery pack is the standard choice, along with a robust power distribution system.
-   **Thermal Management**: The onboard compute module (Jetson) and the high-torque motors generate significant heat. Active cooling solutions, such as fans and heat sinks, are a mandatory part of the robot's design to prevent thermal throttling and hardware damage.