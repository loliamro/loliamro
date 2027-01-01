<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/hero/hero-mobile.svg">
  <img alt="Amr Jallad. Computer Engineering and Artificial Intelligence. Twenty-four white lines on black, each one a real recorded heartbeat." src="assets/hero/hero-desktop.svg" width="100%">
</picture>
</p>

<p>
<a href="https://www.linkedin.com/in/amrjallad/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/linkedin-dark.svg"><img alt="LinkedIn" src="assets/links/linkedin-light.svg" height="40"></picture></a>
<a href="https://www.youtube.com/@amr_kamal_jallad"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/youtube-dark.svg"><img alt="YouTube" src="assets/links/youtube-light.svg" height="40"></picture></a>
<a href="#research"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/links/research-dark.svg"><img alt="Research papers" src="assets/links/research-light.svg" height="40"></picture></a>
</p>

I'm a senior Computer Engineering student at Abu Dhabi University, concentrating in Artificial Intelligence. I work where hardware meets inference: wearables that monitor patients, signal-processing pipelines for physiological data, and small models that run on the device itself. My research interest is AI for biomedical and medical applications, with a focus on cancer.

- **Education:** B.Sc. Computer Engineering (AI), Abu Dhabi University, expected 2027
- **Now:** Publishing research and chairing the IEEE ADU Student Branch
- **Based in:** Abu Dhabi, United Arab Emirates

<p>
<a href="https://github.com/amrjalad/ECG-IIR-Filter-Design"><picture>
  <source media="(max-width: 600px)" srcset="assets/music/music-mobile.svg">
  <img alt="A record player spinning a track called Heartbeat by Amr Jallad: a real 20-second ECG at 73 beats per minute." src="assets/music/music-desktop.svg" width="100%">
</picture></a>
</p>

[Projects](#selected-projects)&nbsp;&nbsp;·&nbsp; [Leadership](#leadership)&nbsp;&nbsp;·&nbsp; [Expertise](#expertise)&nbsp;&nbsp;·&nbsp; [All repositories](https://github.com/amrjalad?tab=repositories)

## Research

### GuardBand AI: A Wearable Edge-Computing System for Real-Time Fall Detection and Behavioral Anomaly Monitoring in Elderly Patients

A wrist-worn device that detects falls and unusual behavior on the microcontroller, with no cloud connection. It learns each wearer's normal motion during a 60-second calibration.

- **Area:** Wearable health monitoring, edge computing
- **Built with:** ESP32, MPU6050, C++, Python
- **Available on:** [ResearchGate](https://www.researchgate.net/publication/407328286_GuardBand_AI_A_Wearable_Edge-Computing_System_for_Real-Time_Fall_Detection_and_Behavioral_Anomaly_Monitoring_in_Elderly_Patients)&nbsp;&nbsp;·&nbsp; [Implementation](https://github.com/amrjalad/guardband-ai-fall-detection)

### AI-Powered Neuroadaptive Interfaces Using Wearable EEG-Based Brain-Computer Interfaces for Structural UI Adaptation

How wearable EEG and AI can adapt the structure of a user interface to the user's brain signals.

- **Area:** Brain-computer interfaces, human-computer interaction
- **Topics:** EEG, BCI, artificial intelligence
- **Available on:** [ResearchGate](https://www.researchgate.net/publication/407325981_AI-Powered_Neuroadaptive_Interfaces_Using_Wearable_EEG-Based_Brain-Computer_Interfaces_for_Structural_UI_Adaptation)

## Selected projects

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/projects/robot-mobile-dark.webp">
  <source media="(max-width: 600px)" srcset="assets/projects/robot-mobile-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/robot-desktop-dark.webp">
  <img alt="Smart Vacuum Robot seen from the front and with its cover off, beside its route: two laps of a 2 m by 1 m arena with eight 90 degree turns." src="assets/projects/robot-desktop-light.webp" width="100%">
</picture>
</p>

### Smart Vacuum Robot

An autonomous Raspberry Pi 4 robot that cleans the perimeter of an arena and doubles as a security camera. A gyroscope stops each turn inside an 84.8–88° window, which cured the overshoot of a single target angle. An ultrasonic sensor stops it 25 cm from walls, and a web dashboard streams live video with motion detection and Telegram alerts.

**Winner of the CEN425 IoT course competition.** I wrote the navigation, vision and dashboard software and designed the 3D-printed chassis.

Raspberry Pi, Python, OpenCV, lgpio&nbsp;&nbsp;·&nbsp; [Repository](https://github.com/amrjalad/Smart-Vacuum-Robot)&nbsp;&nbsp;·&nbsp; [Video](https://www.youtube.com/watch?v=FAOpOLqUXrA)

<br>

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/projects/ecg-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/projects/ecg-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/ecg-desktop-dark.svg">
  <img alt="Four seconds of a real ECG in three stages: recorded, cleaned, and filtered to the QRS band with every heartbeat marked." src="assets/projects/ecg-desktop-light.svg" width="100%">
</picture>
</p>

### ECG IIR Filter Design

Two filter chains for a recorded ECG. The first removes baseline drift and cuts noise above 50 Hz by 43 dB while keeping the P, QRS and T waves. The second isolates the 5–26 Hz QRS band for beat detection.

**All 24 heartbeats detected** in one 20-second recording, with a constant 42 ms delay that matches the filter's group delay.

MATLAB, Chebyshev II and Butterworth IIR&nbsp;&nbsp;·&nbsp; [Repository](https://github.com/amrjalad/ECG-IIR-Filter-Design)&nbsp;&nbsp;·&nbsp; [Report](https://github.com/amrjalad/ECG-IIR-Filter-Design/blob/main/Lab2_Report.pdf)

<br>

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/projects/guardband-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/projects/guardband-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/guardband-desktop-dark.svg">
  <img alt="Thirty seconds of acceleration recorded by the GuardBand wrist prototype, crossing the 1.8 g impact threshold once." src="assets/projects/guardband-desktop-light.svg" width="100%">
</picture>
</p>

### GuardBand: AI Fall Detection

The hardware behind the paper above. A six-state machine follows the sequence of a fall, from free fall to impact to stillness, while a personal statistical baseline flags tremor, slow collapse and long inactivity. Sensors are read at 100 Hz and streamed over Wi-Fi to a Python dashboard. The parts cost under $15.

**Passed all eight scripted bench scenarios**, including a 30-second walk with no false alarm. It is a prototype tuned on one user and has not been clinically validated.

ESP32, MPU6050, C++, Python&nbsp;&nbsp;·&nbsp; [Repository](https://github.com/amrjalad/guardband-ai-fall-detection)

<br>

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/projects/cabin-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/projects/cabin-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cabin-desktop-dark.svg">
  <img alt="Ten sensor readings feed a 6.4 KB convolutional network. Test results: 199 of 199 Normal, 200 of 200 Caution and 199 of 200 Alert windows correct." src="assets/projects/cabin-desktop-light.svg" width="100%">
</picture>
</p>

### AI Cabin Condition Monitor

A neural network small enough to run on an Arduino. It reads three seconds of temperature, light and motion, then labels a vehicle cabin Normal, Caution or Alert on an LCD, with no internet connection.

**598 of 599 test windows classified correctly (99.8%)** on a controlled dataset the team recorded itself. I handled the hardware and data collection in a team of three.

TensorFlow Lite Micro, Arduino Nano 33 BLE Sense, Python&nbsp;&nbsp;·&nbsp; [Repository](https://github.com/amrjalad/AI-Cabin-Condition-Monitor)&nbsp;&nbsp;·&nbsp; [Video](https://www.youtube.com/shorts/H5C3fHJLsO8)

## More projects

**Robotics**

- [Bluetooth Sumo Robot](https://github.com/amrjalad/Bluetooth-Sumo-Robot): a PS4-controlled robot with an ESP32 radio, Arduino motor control and a 3D-printed wedge. Measured 15 m range and about 130 ms from joystick to motor. Team project.

**Signal processing**

- [Sound Recognition and Visualization](https://github.com/amrjalad/Sound-Recognition-and-Visualization): a MATLAB app that records audio and shows its spectrum, power density and spectrogram, with an FIR noise filter written from scratch.

**Electronics**

- [6 V Lead-Acid Battery Charger](https://github.com/amrjalad/6V-Lead-Acid-Battery-Charger): a discrete series regulator taken from LTspice to a tested PCB, with 0.73% voltage regulation. Team project.
- [RC High-Pass Filter](https://github.com/amrjalad/RC-High-Pass-Filter): a 15.9 kHz first-order filter, simulated in Multisim and measured on a breadboard. Team project.

**Computer systems**

- [CPU Scheduling Fairness Simulator](https://github.com/amrjalad/CPU-Scheduling-Fairness-Simulator): six scheduling algorithms in C, compared across four workloads for speed and Jain's fairness index.

**Data and tools**

- [Researchly](https://github.com/amrjalad/researchly): a Claude skill for planning research, reviewing literature and checking citations.
- [F1 2025 Champion Predictor](https://github.com/amrjalad/Predict-The-2025-F1-World-Champion-Using-Python-Pandas-Seaborn): projects final standings from each driver's early-season average.
- [Student Grade Predictor](https://github.com/amrjalad/Linear-Regression): linear regression on earlier grades, study time, failures and absences.

## Leadership

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/leadership/timeline-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/leadership/timeline-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/leadership/timeline-desktop-dark.svg">
  <img alt="Timeline of leadership roles from December 2023 to today. The same roles and dates are listed below." src="assets/leadership/timeline-desktop-light.svg" width="100%">
</picture>
</p>

#### Current

**Chair**, IEEE Abu Dhabi University Student Branch<br>
July 2026 – present. Leading the branch's reactivation, its executive team and its technical events.

**Senior Advisor**, Google Developer Groups on Campus, ADU<br>
September 2026 – present. Previously Co-Lead (July 2025 – September 2026) and AI Lead (October 2024 – August 2025).

**Under-Secretary-General of Design**, ADU Model United Nations<br>
July 2025 – present. Leading the conference's visual identity.

**Python Community Lead**, ADU Cybersecurity Club<br>
December 2023 – present. Running workshops and mentoring members in Python and machine learning.

#### Previous

**Marketing Coordinator Lead**, ADU Student Council<br>
August 2025 – July 2026. Elected by the student body.

## Recognition

**Competition Winner**, Smart Vacuum Robot<br>
CEN425 Internet of Things, Abu Dhabi University

**Outstanding Volunteer Award**<br>
Abu Dhabi University Student Council, 2024

**Certificates**

- IBM: Machine Learning with Python
- Google: MENA Tech Skill Initiative
- Google Cloud: Responsible AI, Visual Inspection AI, BigQuery Insights, Natural Language API
- ZainTECH × RIT Data Challenge: participant

## Expertise

- **Programming:** Python, C, C++, MATLAB
- **Machine learning:** TensorFlow, TensorFlow Lite Micro, scikit-learn, OpenCV
- **Signal processing:** IIR and FIR filter design, FFT and spectral analysis, ECG and audio
- **Embedded and IoT:** Raspberry Pi, ESP32, Arduino, I²C, UART, Bluetooth
- **Electronics and CAD:** LTspice, Multisim, EasyEDA, Autodesk Inventor, Fusion
- **Data:** NumPy, Pandas, Seaborn, BigQuery
- **Development:** Git, Linux, Google Cloud, Tkinter

## Contact

The best way to reach me is LinkedIn.

- **LinkedIn:** [amrjallad](https://www.linkedin.com/in/amrjallad/)
- **YouTube:** [Engineer Amr](https://www.youtube.com/@amr_kamal_jallad)
- **ResearchGate:** [GuardBand AI](https://www.researchgate.net/publication/407328286_GuardBand_AI_A_Wearable_Edge-Computing_System_for_Real-Time_Fall_Detection_and_Behavioral_Anomaly_Monitoring_in_Elderly_Patients)&nbsp;&nbsp;·&nbsp; [Neuroadaptive Interfaces](https://www.researchgate.net/publication/407325981_AI-Powered_Neuroadaptive_Interfaces_Using_Wearable_EEG-Based_Brain-Computer_Interfaces_for_Structural_UI_Adaptation)
- **GitHub:** [amrjalad](https://github.com/amrjalad)
