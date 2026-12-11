# -*- coding: utf-8 -*-
"""Publication database for Prof. Byung Moo Lee's homepage.

Sources: curated list on https://sites.google.com/view/blee/publications (Nov. 2026),
Google Scholar profile T7lJFB0AAAAJ (metrics, volume/issue corrections), Crossref (DOIs),
the Sejong University faculty page (research-activities.do; Sejong-era Korean patents), the CICS 2026 papers,
and KIPRIS (official English titles and numbers of the Korean patents).
A '*' after a name marks a corresponding author, as on the original site.

Journal line format (fields separated by ' | '):
authors | title | venue | volume | number | pages/article | month | year | doi | abbr | tags | flags
tags : mimo, wave (waveform/OTFS/PAPR), quantum, uav, underwater, ai
flags: sel (selected publication), survey (survey/tutorial/overview), mag (magazine)
"""

JOURNALS = r"""
N. M. E. P. Astiti, Z. Ramadhan, M. C. Mayarakaca, B. M. Lee* | MIMO-Aware Patching Transformer With Spatial–Spectral Encoding for Hybrid-Field Channel Estimation in XL-MIMO Systems | IEEE Internet of Things Journal | 13 | 23 | 57065–57081 | Dec. | 2026 | 10.1109/JIOT.2026.3733353 | IoT-J | ai,mimo | sel
B. M. Lee* | OTFS with Emerging Technologies for High-Mobility IoT Networks | IEEE Communications Magazine | 64 | 10 | 105–111 | Oct. | 2026 | 10.1109/MCOM.001.2500329 | ComMag | wave | sel,mag
B. M. Lee* | Enhancing Hyper-Connectivity in High-Density LoS Channels for Massive MIMO IoT Systems | IEEE Transactions on Consumer Electronics | 72 | 2 | 3353–3364 | May | 2026 | 10.1109/TCE.2026.3663562 | TCE | mimo |
M. C. Mayarakaca, B. M. Lee* | Performance Analysis of UAV-Assisted RF-EH and NOMA for D2D Wireless Sensor Networks with kNN-Based User Selection | Journal of Communications and Networks | 28 | 2 | 213–222 | Apr. | 2026 | 10.23919/JCN.2025.000090 | JCN | uav |
M. A. K. Respati, B. M. Lee* | CSI-Based Beamforming and Localization for Massive MIMO Using Deep Learning | Journal of Communications and Networks | 28 | 2 | 250–263 | Apr. | 2026 | 10.23919/JCN.2025.000099 | JCN | ai,mimo |
A. A. Puspitasari, B. M. Lee* | Quantum Reinforcement Learning for UAV-Enhanced Next-Generation Wireless Communications | IEEE Communications Surveys & Tutorials | 28 | | 3089–3124 | Jan. | 2026 | 10.1109/COMST.2025.3632908 | COMST | quantum,uav | sel,survey
N. M. E. P. Astiti, B. M. Lee* | A Survey of Quantum Deep Reinforcement Learning for Resource Allocation in Future Wireless Networks | IEEE Communications Surveys & Tutorials | 28 | | 109–148 | Jan. | 2026 | 10.1109/COMST.2025.3638435 | COMST | quantum | sel,survey
T. T. An, A. Argyriou, A. A. Puspitasari, S. L. Cotton, B. M. Lee* | Efficient Automatic Modulation Classification for Next-Generation Wireless Networks | IEEE Transactions on Green Communications and Networking | 10 | | 249–259 | Jan. | 2026 | 10.1109/TGCN.2025.3574278 | TGCN | ai | sel
B. M. Lee*, H. Yang | Supporting Massive IoT Connectivity With Sectorized Massive MIMO | IEEE Transactions on Green Communications and Networking | 9 | 4 | 1823–1836 | Dec. | 2025 | 10.1109/TGCN.2025.3548634 | TGCN | mimo | sel
M. A. K. Respati, B. M. Lee* | Multi-Task Deep Learning with Adaptive CSI Filtering for Joint Beamforming and Localization | IEEE Access | 13 | | 200656–200668 | Dec. | 2025 | 10.1109/ACCESS.2025.3637036 | Access | ai |
A. Wibisono, H.-K. Song, B. M. Lee* | A Survey of Multi-Agent Reinforcement Learning for Cooperative Control in Multi-AUV Systems | IEEE Access | 13 | | 161505–161528 | Sep. | 2025 | 10.1109/ACCESS.2025.3609457 | Access | underwater,ai | survey
A. Wibisono, H.-K. Song, B. M. Lee* | Energy-Aware MARL for Coordinated Data Collection in Multi-AUV Systems | IEEE Access | 13 | | 155835–155854 | Sep. | 2025 | 10.1109/ACCESS.2025.3606016 | Access | underwater |
M. C. Mayarakaca, B. M. Lee* | Deep Learning-Based Two-Step Denoising and Detection for MIMO-NOMA under Imperfect Conditions | IEEE Communications Letters | 29 | 8 | 1874–1878 | Aug. | 2025 | 10.1109/LCOMM.2025.3578081 | IEEE CL | ai |
V. A. Nugroho, B. M. Lee* | GPS-Aided Deep Learning for Beam Prediction and Tracking in UAV mmWave Communication | IEEE Access | 13 | | 117065–117077 | Jul. | 2025 | 10.1109/ACCESS.2025.3586594 | Access | uav,ai |
A. A. Puspitasari, B. M. Lee* | TD3 Algorithm-Based SWIPT with UAV-RIS Assistance for MIMO Communication | IEEE Transactions on Vehicular Technology | 74 | 4 | 6284–6293 | Apr. | 2025 | 10.1109/TVT.2024.3521000 | TVT | uav | sel
A. Wibisono, H.-K. Song, B. M. Lee* | Low-Cost Visual-Based Communication for Diver-Assist AUVs | IEEE Sensors Journal | 25 | 7 | 12167–12171 | Apr. | 2025 | 10.1109/JSEN.2025.3540073 | JSEN | underwater |
B. M. Lee* | Efficient Resource Management for Massive MIMO in High-Density Massive IoT Networks | IEEE Transactions on Mobile Computing | 24 | 3 | 1963–1980 | Mar. | 2025 | 10.1109/TMC.2024.3486712 | TMC | mimo | sel
B. M. Lee* | Massive MIMO for Massive Industrial Internet of Things Networks: Operation, Performance, and Challenges | IEEE Transactions on Cognitive Communications and Networking | 10 | 6 | 2119–2135 | Dec. | 2024 | 10.1109/TCCN.2024.3392739 | TCCN | mimo | sel
B. M. Lee* | Leveraging Massive MIMO for Enhanced Energy Efficiency in High-Density IoT Networks | Mathematics | 12 | 22 | 3539 | Nov. | 2024 | 10.3390/math12223539 | Mathematics | mimo |
M. A. K. Respati, B. M. Lee* | A Survey on Machine Learning Enhanced Integrated Sensing and Communication Systems: Architectures, Algorithms, and Applications | IEEE Access | 12 | | 170946–170964 | Nov. | 2024 | 10.1109/ACCESS.2024.3501363 | Access | ai | survey
R. Ramli, B. M. Lee* | An Overview of Deep Learning for Resource Management in mmWave-NOMA | IEEE Access | 12 | | 167883–167905 | Nov. | 2024 | 10.1109/ACCESS.2024.3497137 | Access | ai | survey
V. A. Nugroho, B. M. Lee* | A Survey of Federated Learning for mmWave Massive MIMO | IEEE Internet of Things Journal | 11 | 16 | 27167–27183 | Aug. | 2024 | 10.1109/JIOT.2024.3397302 | IoT-J | ai,mimo | sel,survey
H. Q. Tran*, S. N. Sur, B. M. Lee* | A Comprehensive Analytical Framework under Practical Constraints for a Cooperative NOMA System Empowered by SWIPT IoT | Mathematics | 12 | 14 | 2249 | Jul. | 2024 | 10.3390/math12142249 | Mathematics | |
H. Q. Tran, B. M. Lee* | Enhancing Reconfigurable Intelligent Surface-Enabled Cognitive Radio Networks for Sixth Generation and Beyond: Performance Analysis and Parameter Optimization | Sensors | 24 | 15 | 4869 | Jul. | 2024 | 10.3390/s24154869 | Sensors | |
B. M. Lee* | Efficient Power Control Strategies for Massive MIMO in High-Density Massive IoT Networks | IEEE Internet of Things Journal | 11 | 12 | 21773–21787 | Jun. | 2024 | 10.1109/JIOT.2024.3378688 | IoT-J | mimo |
B. M. Lee*, H. Yang | A Sectorized RS Reuse Massive MIMO for Massive IoT Networks | IEEE Transactions on Mobile Computing | 23 | 5 | 4908–4917 | May | 2024 | 10.1109/TMC.2023.3298577 | TMC | mimo | sel
T.-A. Nguyen, H.-V. Nguyen, D.-T. Do, B. M. Lee* | Impacts of Co-Channel Interference on Performance of Downlink IRS-NOMA Systems | IEEE Access | 12 | | 61860–61876 | May | 2024 | 10.1109/ACCESS.2024.3395301 | Access | |
M. C. Mayarakaca, B. M. Lee* | A Survey on Non-Orthogonal Multiple Access for Unmanned Aerial Vehicle Networks: Machine Learning Approach | IEEE Access | 12 | | 51138–51165 | Apr. | 2024 | 10.1109/ACCESS.2024.3385860 | Access | uav,ai | survey
H. Q. Tran, B. M. Lee* | RIS-NOMA-Assisted Short-Packet Communication with Direct Links | Journal of King Saud University – Computer and Information Sciences | 36 | 3 | 101979 | Mar. | 2024 | 10.1016/j.jksuci.2024.101979 | JKSUCIS | |
A. Wibisono, M. H. Alsharif, H.-K. Song, B. M. Lee* | A Survey on Underwater Wireless Power and Data Transfer System | IEEE Access | 12 | | 34942–34957 | Mar. | 2024 | 10.1109/ACCESS.2024.3373791 | Access | underwater | survey
B. M. Lee* | Exploring the Impact of Power Control Strategies for Enhanced IoT Connectivity in Massive MIMO | IEEE Internet of Things Journal | 11 | 3 | 4645–4667 | Feb. | 2024 | 10.1109/JIOT.2023.3299382 | IoT-J | mimo |
M. Tran, L.-T. Tu, B. V. Minh*, Q.-S. Nguyen, L. Rejfek, B. M. Lee* | Security and Reliability Analysis of the Power Splitting-Based Relaying in Wireless Sensors Network | Sensors | 24 | 4 | 1300 | Feb. | 2024 | 10.3390/s24041300 | Sensors | |
B. M. Lee*, H. Yang | Performance of a Massive MIMO IoT System with Random Non-Orthogonal Reference Signals | IEEE Internet of Things Journal | 11 | 1 | 1644–1661 | Jan. | 2024 | 10.1109/JIOT.2023.3290166 | IoT-J | mimo |
A. Wibisono, Md. J. Piran, H.-K. Song, B. M. Lee* | An Autonomous Underwater Vehicle Navigation Technique for Inspection and Data Acquisition in UWSNs | IEEE Access | 12 | | 8641–8654 | Jan. | 2024 | 10.1109/ACCESS.2024.3353382 | Access | underwater |
J. B. Awotunde, S. N. Sur, R. G. Jimoh, D. R. Aremu, D.-T. Do, B. M. Lee* | FL_GIoT: Federated Learning Enabled Edge-Based Green Internet of Things System: A Comprehensive Survey | IEEE Access | 11 | | 136150–136165 | Dec. | 2023 | 10.1109/ACCESS.2023.3335245 | Access | ai | survey
A. A. Puspitasari, T. T. An, M. H. Alsharif, B. M. Lee* | Emerging Technologies for 6G Communication Networks: Machine Learning Approaches | Sensors | 23 | 18 | 7709 | Sep. | 2023 | 10.3390/s23187709 | Sensors | ai | survey
T. N. Nguyen, B. V. Minh*, D.-H. Tran, T.-L. Le, A.-T. Le, Q.-S. Nguyen, B. M. Lee* | Security–Reliability Analysis of AF Full-Duplex Relay Networks Using Self-Energy Recycling and Deep Neural Networks | Sensors | 23 | 17 | 7618 | Sep. | 2023 | 10.3390/s23177618 | Sensors | ai |
A. Wibisono, Md. J. Piran, H.-K. Song, B. M. Lee* | A Survey on Unmanned Underwater Vehicles: Challenges, Enabling Technologies, and Future Research Directions | Sensors | 23 | 17 | 7321 | Aug. | 2023 | 10.3390/s23177321 | Sensors | underwater | survey
S. H. Alvi, B. Ali, J. Mirza, M. A. Javed, A. Fida, B. M. Lee*, T. Bashir | Performance Analysis of IRS-Assisted THz Communication Systems over α-μ Fading Channels with Pointing Errors | Sensors | 23 | 16 | 7028 | Aug. | 2023 | 10.3390/s23167028 | Sensors | |
B. M. Lee* | Enhancing IoT Connectivity in Massive MIMO Networks through Systematic Scheduling and Power Control Strategies | Mathematics | 11 | 13 | 3012 | Jul. | 2023 | 10.3390/math11133012 | Mathematics | mimo |
N. Zamir, B. Ali, M. F. U. Butt, M. A. Javed, B. M. Lee*, S. X. Ng | Cooperative Jamming-Assisted Untrusted Relaying Based on Game Theory for Next-Generation Communication Systems | Applied Sciences | 13 | 13 | 7863 | Jul. | 2023 | 10.3390/app13137863 | Appl. Sci. | |
B. M. Lee*, H. Yang | Blocking Probability of Massive MIMO: What is the Capacity of a Massive MIMO IoT System? | Journal of the Franklin Institute | 360 | 8 | 5354–5374 | May | 2023 | 10.1016/j.jfranklin.2023.03.050 | JFI | mimo |
B. M. Lee*, H. Yang | Optimized Power Control Strategy in Massive MIMO for Distributed IoT Networks | Future Generation Computer Systems | 141 | | 433–447 | Apr. | 2023 | 10.1016/j.future.2022.11.030 | FGCS | mimo |
A. A. Puspitasari, B. M. Lee* | A Survey on Reinforcement Learning for Reconfigurable Intelligent Surfaces in Wireless Communications | Sensors | 23 | 5 | 2554 | Feb. | 2023 | 10.3390/s23052554 | Sensors | ai | survey
T. T. An, B. M. Lee* | Robust Automatic Modulation Classification in Low Signal to Noise Ratio | IEEE Access | 11 | | 7860–7872 | Jan. | 2023 | 10.1109/ACCESS.2023.3238995 | Access | ai |
B. M. Lee* | Systematic Operations of Massive MIMO for Internet of Things Networks | Expert Systems with Applications | 210 | | 118444 | Dec. | 2022 | 10.1016/j.eswa.2022.118444 | ESWA | mimo |
T. V. Tung, T. T. An, B. M. Lee* | Joint Resource and Trajectory Optimization for Energy Efficiency Maximization in UAV-Based Networks | Mathematics | 10 | 20 | 3840 | Oct. | 2022 | 10.3390/math10203840 | Mathematics | uav |
B. M. Lee*, H. Yang | Energy Efficient Scheduling and Power Control of Massive MIMO in Massive IoT Networks | Expert Systems with Applications | 200 | | 116920 | Aug. | 2022 | 10.1016/j.eswa.2022.116920 | ESWA | mimo |
B. M. Lee* | Cell-Free Massive MIMO for Massive Low-Power Internet of Things Networks | IEEE Internet of Things Journal | 9 | 9 | 6520–6535 | May | 2022 | 10.1109/JIOT.2021.3112195 | IoT-J | mimo | sel
B. M. Lee*, H. Yang | Energy Efficient Massive MIMO in Massive Industrial Internet of Things Networks | IEEE Internet of Things Journal | 9 | 5 | 3657–3671 | Mar. | 2022 | 10.1109/JIOT.2021.3098277 | IoT-J | mimo | sel
A. C. Pogaku, D.-T. Do*, B. M. Lee*, N. D. Nguyen | UAV-Assisted RIS for Future Wireless Communications: A Survey on Optimization and Performance Analysis | IEEE Access | 10 | | 16320–16336 | Feb. | 2022 | 10.1109/ACCESS.2022.3149054 | Access | uav | survey
B. M. Lee* | Massive MIMO for Underwater Industrial Internet of Things Networks | IEEE Internet of Things Journal | 8 | 20 | 15542–15552 | Oct. | 2021 | 10.1109/JIOT.2021.3073197 | IoT-J | mimo,underwater |
S. Yadav*, A. Pandey, D.-T. Do, B. M. Lee, A. Silva | Secure Cognitive Radio-Enabled Vehicular Communications under Spectrum-Sharing Constraints | Sensors | 21 | 21 | 7160 | Oct. | 2021 | 10.3390/s21217160 | Sensors | |
M. Rahim, R. Hussain, I. L. Khan, A. N. Alvi, M. A. Javed, A. Shakeel, Q. U. Hasan, B. M. Lee*, S. A. Malik | Self-Organized Efficient Spectrum Management through Parallel Sensing in Cognitive Radio Network | Wireless Communications and Mobile Computing | 2021 | | 5552012 | Aug. | 2021 | 10.1155/2021/5552012 | WCMC | |
B. M. Lee* | Massive MIMO with Downlink Energy Efficiency Operation in Industrial Internet of Things | IEEE Transactions on Industrial Informatics | 17 | 7 | 4669–4680 | Jul. | 2021 | 10.1109/TII.2020.3019049 | TII | mimo |
B. M. Lee* | Energy-Efficient Operation of Massive MIMO in Industrial Internet-of-Things Networks | IEEE Internet of Things Journal | 8 | 9 | 7252–7269 | May | 2021 | 10.1109/JIOT.2020.3039236 | IoT-J | mimo |
S. A. Alvi, R. Hussain, A. Shakeel, M. A. Javed, Q. U. Hasan, B. M. Lee*, S. A. Malik | QoS-Oriented Optimal Relay Selection in Cognitive Radio Networks | Wireless Communications and Mobile Computing | 2021 | | 5580963 | Apr. | 2021 | 10.1155/2021/5580963 | WCMC | |
A.-T. Le, N.-D. X. Ha, D.-T. Do, S. Yadav, B. M. Lee* | Enabling NOMA in Overlay Spectrum Sharing in Hybrid Satellite-Terrestrial Systems | IEEE Access | 9 | | 56616–56629 | Apr. | 2021 | 10.1109/ACCESS.2021.3072362 | Access | |
B. M. Lee* | Adaptive Switching Scheme for RS Overhead Reduction in Massive MIMO with Industrial Internet of Things | IEEE Internet of Things Journal | 8 | 4 | 2585–2602 | Feb. | 2021 | 10.1109/JIOT.2020.3019029 | IoT-J | mimo |
H. K. Lee, B. M. Lee* | An Underwater Acoustic Channel Modeling for Internet of Things Networks | Wireless Personal Communications | 116 | 3 | 2697–2722 | Feb. | 2021 | 10.1007/s11277-020-07817-x | WPC | underwater |
A. Iqbal*, R. Hussain*, A. Shakeel, I. L. Khan, M. A. Javed, Q. U. Hasan, B. M. Lee*, S. A. Malik | Enhanced Spectrum Access for QoS Provisioning in Multi-Class Cognitive D2D Communication System | IEEE Access | 9 | | 33608–33624 | Feb. | 2021 | 10.1109/ACCESS.2021.3060961 | Access | |
A. Haider, T. Khan, M. U. Rahman, B. M. Lee, H. S. Kim* | Quintuple Band Antenna for Wireless Applications with Small Form Factor | Computers, Materials & Continua | 66 | 3 | 2241–2251 | | 2021 | 10.32604/cmc.2021.013908 | CMC | |
A. Hemanth, K. Umamaheswari, A. C. Pogaku, D.-T. Do*, B. M. Lee* | Outage Performance Analysis of Reconfigurable Intelligent Surfaces-Aided NOMA under Presence of Hardware Impairment | IEEE Access | 8 | | 212156–212165 | Nov. | 2020 | 10.1109/ACCESS.2020.3039966 | Access | |
D.-T. Do*, T.-L. Nguyen, K. M. Rabie, X. Li, B. M. Lee* | Throughput Analysis of Multipair Two-Way Replaying Networks with NOMA and Imperfect CSI | IEEE Access | 8 | | 128942–128953 | Jul. | 2020 | 10.1109/ACCESS.2020.3008674 | Access | |
M. A. Javed*, M. Z. Khan*, U. Zafar, M. F. Siddiqui, R. Badar, B. M. Lee*, F. Ahmad | ODPV: An Efficient Protocol to Mitigate Data Integrity Attacks in Intelligent Transport Systems | IEEE Access | 8 | | 114733–114740 | Jun. | 2020 | 10.1109/ACCESS.2020.3004444 | Access | |
B. M. Lee*, H. Yang | Massive MIMO with Massive Connectivity for Industrial Internet of Things | IEEE Transactions on Industrial Electronics | 67 | 6 | 5187–5196 | Jun. | 2020 | 10.1109/TIE.2019.2924855 | TIE | mimo | sel
D.-T. Do*, T.-L. Nguyen, B. M. Lee* | Performance Analysis of Cognitive Relay-Assisted Ambient Backscatter with MRC over Nakagami-m Fading Channels | Sensors | 20 | 12 | 3447 | Jun. | 2020 | 10.3390/s20123447 | Sensors | |
D.-T. Do*, A.-T. Le, B. M. Lee* | NOMA in Cooperative Underlay Cognitive Radio Networks under Imperfect SIC | IEEE Access | 8 | | 86180–86195 | May | 2020 | 10.1109/ACCESS.2020.2992660 | Access | |
H. K. Lee, J. H. Cheon, B. M. Lee* | Improved Underwater Horizontal Ranging Algorithm Using Reflected Acoustic Wave | Wireless Personal Communications | 111 | 3 | 1775–1786 | Apr. | 2020 | 10.1007/s11277-019-06956-0 | WPC | underwater |
D.-T. Do*, A.-T. Le, T.-A. Hoang, B. M. Lee* | Cognitive Radio-Assisted NOMA Broadcasting for 5G Cellular V2X Communications: Model of Roadside Unit Selection and SWIPT | Sensors | 20 | 6 | 1786 | Mar. | 2020 | 10.3390/s20061786 | Sensors | |
D.-T. Do*, T.-L. Nguyen, B. M. Lee* | Transmit Antenna Selection Schemes for NOMA with Randomly Moving Interferers in Interference-Limited Environment | Electronics | 9 | 1 | 36 | Jan. | 2020 | 10.3390/electronics9010036 | Electronics | |
D.-T. Do*, C.-B. Le, B. M. Lee* | Robust Transmit Antenna Design for Performance Improvement of Cell-Edge Users: Approach of NOMA and Outage/Ergodic Capacity Analysis | Sensors | 19 | 22 | 4907 | Nov. | 2019 | 10.3390/s19224907 | Sensors | |
D.-T. Do*, M.-S. V. Nguyen, B. M. Lee* | Outage Performance Improvement by Selected User in D2D Transmission and Implementation of Cognitive Radio-Assisted NOMA | Sensors | 19 | 22 | 4840 | Nov. | 2019 | 10.3390/s19224840 | Sensors | |
D.-T. Do*, A.-T. Le, C.-B. Le, B. M. Lee* | On Exact Outage and Throughput Performance of Cognitive Radio Based Non-Orthogonal Multiple Access Networks with and without D2D Link | Sensors | 19 | 15 | 3314 | Aug. | 2019 | 10.3390/s19153314 | Sensors | |
A. Iqbal*, J. J. Tiang, C. K. Lee, B. M. Lee | Tunable Substrate Integrated Waveguide Diplexer with High Isolation and Wide Stopband | IEEE Microwave and Wireless Components Letters | 29 | 7 | 456–458 | Jul. | 2019 | 10.1109/LMWC.2019.2916609 | MWCL | |
D.-T. Do*, A.-T. Le, B. M. Lee* | On Performance Analysis of Underlay Cognitive Radio-Aware Hybrid OMA/NOMA Networks with Imperfect CSI | Electronics | 8 | 7 | 819 | Jul. | 2019 | 10.3390/electronics8070819 | Electronics | |
Y. Yun, Y. Park, B. M. Lee, B. Hyun, Y. Kim* | Distance Estimation Scheme Exploiting IR-UWB Radar with Clutter Suppressing Algorithm in Indoor Environments | Journal of Electrical Engineering & Technology | 14 | 4 | 1759–1769 | Jul. | 2019 | 10.1007/s42835-019-00207-9 | JEET | |
F. Jameel, T. Ristaniemi, I. Khan, B. M. Lee* | Simultaneous Harvest-and-Transmit Ambient Backscatter Communications under Rayleigh Fading | EURASIP Journal on Wireless Communications and Networking | 2019 | | 166 | Jun. | 2019 | 10.1186/s13638-019-1480-7 | JWCN | |
D.-T. Do*, M.-S. V. Nguyen, T.-A. Hoang, B. M. Lee* | Exploiting Joint Base Station Equipped Multiple Antenna and Full-Duplex D2D Users in Power Domain Division Based Multiple Access Networks | Sensors | 19 | 11 | 2475 | Jun. | 2019 | 10.3390/s19112475 | Sensors | |
M. I. Khan, M. I. Khattak, G. Witjaksono, Z. U. Barki, S. Ullah, I. Khan, B. M. Lee* | Experimental Investigation of a Planar Antenna with Band Rejection Features for Ultra-Wide Band (UWB) Wireless Networks | International Journal of Antennas and Propagation | 2019 | | 2164716 | Jun. | 2019 | 10.1155/2019/2164716 | IJAP | |
N. Iqbal, S. Ali, I. Khan, B. M. Lee* | Adaptive Edge Preserving Weighted Mean Filter for Removing Random-Valued Impulse Noise | Symmetry | 11 | 3 | 395 | Mar. | 2019 | 10.3390/sym11030395 | Symmetry | |
A. Iqbal*, A. Smida, O. A. Saraereh, Q. H. Alsafasfeh, N. K. Mallat, B. M. Lee* | Cylindrical Dielectric Resonator Antenna-Based Sensors for Liquid Chemical Detection | Sensors | 19 | 5 | 1200 | Mar. | 2019 | 10.3390/s19051200 | Sensors | |
B. M. Lee*, M. Patil, P. Hunt, I. Khan | An Easy Network Onboarding Scheme for Internet of Things Networks | IEEE Access | 7 | | 8763–8772 | Jan. | 2019 | 10.1109/ACCESS.2018.2890072 | Access | |
O. A. Saraereh, I. Khan, B. M. Lee* | An Efficient Neighbor Discovery Scheme for Mobile WSN | IEEE Access | 7 | | 4843–4855 | Jan. | 2019 | 10.1109/ACCESS.2018.2886779 | Access | |
O. A. Saraereh, I. Khan, B. M. Lee*, A. Tahat | Efficient Pilot Decontamination Schemes in 5G Massive MIMO Systems | Electronics | 8 | 1 | 55 | Jan. | 2019 | 10.3390/electronics8010055 | Electronics | mimo |
O. A. Saraereh, I. Khan, B. M. Lee*, A. K. S. Al-Bayati | Modeling and Analysis of Wearable Antennas | Electronics | 8 | 1 | 7 | Jan. | 2019 | 10.3390/electronics8010007 | Electronics | |
B. M. Lee* | Multi-Point Media Content Sharing Scheme in Internet of Things Networks | IEEE Access | 6 | | 71360–71367 | Dec. | 2018 | 10.1109/ACCESS.2018.2881236 | Access | |
B. M. Lee* | Energy Efficient Selected Mapping Schemes Based on Antenna Grouping for Industrial Massive MIMO-OFDM Antenna Systems | IEEE Transactions on Industrial Informatics | 14 | 11 | 4804–4814 | Nov. | 2018 | 10.1109/TII.2018.2803118 | TII | mimo,wave |
B. M. Lee*, H. Song, J.-S. Lee | Implementation of a Regional Spectrum Sensing Based Cognitive Radio System for Digital TV White Space | IETE Technical Review | 35 | 6 | 590–598 | Nov. | 2018 | 10.1080/02564602.2017.1354731 | IETE TR | |
B. M. Lee* | Improved Energy Efficiency of Massive MIMO-OFDM in Battery-Limited IoT Networks | IEEE Access | 6 | | 38147–38160 | Jun. | 2018 | 10.1109/ACCESS.2018.2851591 | Access | mimo |
B. M. Lee*, H. Yang | Massive MIMO for Industrial Internet of Things in Cyber-Physical Systems | IEEE Transactions on Industrial Informatics | 14 | 6 | 2641–2652 | Jun. | 2018 | 10.1109/TII.2017.2787988 | TII | mimo | sel
T.-D. Lee, B. M. Lee, W. Noh | Hierarchical Cloud Computing Architecture for Context-Aware IoT Services | IEEE Transactions on Consumer Electronics | 64 | 2 | 222–230 | May | 2018 | 10.1109/TCE.2018.2844724 | TCE | |
B. M. Lee* | Calibration for Channel Reciprocity in Industrial Massive MIMO Antenna Systems | IEEE Transactions on Industrial Informatics | 14 | 1 | 221–230 | Jan. | 2018 | 10.1109/TII.2017.2749431 | TII | mimo |
B. M. Lee* | Simplified Antenna Group Determination of RS Overhead Reduced Massive MIMO for Wireless Sensor Networks | Sensors | 18 | 1 | 84 | Jan. | 2018 | 10.3390/s18010084 | Sensors | mimo |
C. Choi, Y. Baek, B. M. Lee, K. H. Kim, Y. S. Rim | Enhanced Electrical Stability of Nitrate Ligand-Based Hexaaqua Complexes Solution-Processed Ultrathin a-IGZO Transistors | Journal of Physics D: Applied Physics | 50 | 48 | 485107 | Dec. | 2017 | 10.1088/1361-6463/aa9357 | J. Phys. D | |
H. K. Lee, S. W. Heo, B. M. Lee* | Trellis Code Design of Block Interleaved CIOD-STBCs for Time Varying Channels | IEEE Transactions on Vehicular Technology | 66 | 11 | 10542–10545 | Nov. | 2017 | 10.1109/TVT.2017.2727491 | TVT | |
B. M. Lee, Y. S. Rim, W. Noh | A Combination of Selected Mapping and Clipping to Increase Energy Efficiency of OFDM Systems | PLoS ONE | 12 | 10 | e0185965 | Oct. | 2017 | 10.1371/journal.pone.0185965 | PLoS ONE | wave |
Y. S. Rim, M.-J. Keum, Y. Baek, B. M. Lee, K. H. Kim | Film Density Controlled-InGaZnO Multi-Stacked Channel Based Thin-Film Transistors Using a Solution Process | Science of Advanced Materials | 9 | 9 | 1578–1582 | Sep. | 2017 | 10.1166/sam.2017.3175 | Sci. Adv. Mater. | |
B. M. Lee, Y. Kim | Interference-Aware PAPR Reduction Scheme to Increase the Energy Efficiency of Large-Scale MIMO-OFDM Systems | Energies | 10 | 8 | 1184 | Aug. | 2017 | 10.3390/en10081184 | Energies | wave,mimo |
B. M. Lee, Y. Kim | Transmission Power Determination Based on Power Amplifier Operations in Large-Scale MIMO-OFDM Systems | Applied Sciences | 7 | 7 | 709 | Jul. | 2017 | 10.3390/app7070709 | Appl. Sci. | mimo |
B. M. Lee | Energy Efficiency Gain of Cellular Base Stations with Large-Scale Antenna Systems for Green Information and Communication Technology | Sustainability | 9 | 7 | 1123 | Jul. | 2017 | 10.3390/su9071123 | Sustainability | mimo |
B. M. Lee, Y. Kim | Optimal Transmission Power Determination to Increase Energy Efficiency of Large-Scale MIMO Antenna Systems | Journal of Electromagnetic Waves and Applications | 31 | 4 | 383–393 | Mar. | 2017 | 10.1080/09205071.2017.1285727 | JEMWA | mimo |
B. M. Lee, Y. Kim | Beam Grouping Based RS Resource Reuse and De-Contamination in Large Scale MIMO Systems | Applied Sciences | 7 | 1 | 96 | Jan. | 2017 | 10.3390/app7010096 | Appl. Sci. | mimo |
B. M. Lee, Y. Kim | Zero-Forcing and Codebook Based Beamforming Scheme for Practical Usage of Multiuser MIMO-OFDM with Uplink Channel Sounding | International Journal of Communication Systems | 30 | 1 | e2918 | Jan. | 2017 | 10.1002/dac.2918 | IJCS | mimo |
B. M. Lee, Y. Kim | Design of an Energy Efficient Future Base Station with Large-Scale Antenna System | Energies | 9 | 12 | 1083 | Dec. | 2016 | 10.3390/en9121083 | Energies | mimo |
B. M. Lee, Y. Kim | An Adaptive Clipping and Filtering Technique for PAPR Reduction of OFDM Signals | Circuits, Systems, and Signal Processing | 32 | 3 | 1335–1349 | Jun. | 2013 | 10.1007/s00034-012-9512-0 | CSSP | wave |
B. M. Lee, Y. Kim | The Impact of Nonlinear HPA on the Determination of the Impulse Sample Power in IP-OFDM Systems | Wireless Personal Communications | 70 | 4 | 1353–1361 | Jun. | 2013 | 10.1007/s11277-012-0752-x | WPC | wave |
B. M. Lee, Y. Kim | A Guard Band Decision Algorithm Based on Information of Spectrum Masks for OFDM-Based CR Systems | Wireless Personal Communications | 68 | 4 | 1463–1476 | Feb. | 2013 | 10.1007/s11277-012-0534-5 | WPC | wave |
B. M. Lee, Y. Kim, R. J. P. de Figueiredo | Performance Analysis of the Clipping Scheme with SLM Technique for PAPR Reduction of OFDM Signals in Fading Channels | Wireless Personal Communications | 63 | 2 | 331–344 | Mar. | 2012 | 10.1007/s11277-010-0136-z | WPC | wave |
B. M. Lee, R. J. P. de Figueiredo, Y. Kim | A Computationally Efficient Tree-PTS Technique for PAPR Reduction of OFDM Signals | Wireless Personal Communications | 62 | 2 | 431–442 | Jan. | 2012 | 10.1007/s11277-010-0062-0 | WPC | wave |
B. M. Lee, Y. Kim | The Impact of Impulse Postfix Length on the BER Performance of IP-OFDM Systems | International Journal of Communication Systems | 24 | 2 | 269–276 | Feb. | 2011 | 10.1002/dac.1148 | IJCS | wave |
B. M. Lee, R. J. P. de Figueiredo | MIMO-OFDM PAPR Reduction by Selected Mapping Using Side Information Power Allocation | Digital Signal Processing | 20 | 2 | 462–471 | Mar. | 2010 | 10.1016/j.dsp.2009.06.025 | DSP | wave |
B. M. Lee, Y. Kim | Practical Determination of Impulse Sample Power Boosting Factor in Impulse Postfix OFDM Systems | IEEE Communications Letters | 13 | 3 | 187–189 | Mar. | 2009 | 10.1109/LCOMM.2009.082052 | IEEE CL | wave |
R. J. P. de Figueiredo, L. Fang, B. M. Lee* | Design of an Adaptive Predistorter for Solid State Power Amplifier in Wireless OFDM Systems | Research Letters in Signal Processing | 2009 | | 515797 | | 2009 | 10.1155/2009/515797 | RLSP | wave |
B. M. Lee, R. J. P. de Figueiredo | Adaptive Pre-Distorters for Linearization of High Power Amplifiers in OFDM Wireless Communications | Circuits, Systems, and Signal Processing | 25 | 1 | 59–80 | Feb. | 2006 | 10.1007/s00034-004-0901-x | CSSP | wave |
"""

# Book chapters: authors | title | book (with editors) | publisher | year | doi_or_isbn
BOOKS = r"""
B. M. Lee, R. J. P. de Figueiredo | An Enhanced Iterative Flipping PTS Technique for PAPR Reduction of OFDM Signals | Mobile and Wireless Communications: Physical Layer Development and Implementation, S. Ait Fares and F. Adachi, Eds. | INTECH | 2010 | isbn:978-953-307-043-8
B. M. Lee, R. J. P. de Figueiredo | Some New Nonlinear and Symbol Manipulation Techniques to Mitigate Adverse Effects of High PAPR in OFDM Wireless Communications | Advances in Statistical Control, Algebraic Systems Theory, and Dynamical Systems Characteristics: A Tribute to Michael K. Sain, C.-H. Won, C. B. Schrader, and A. N. Michel, Eds. | Birkhäuser Boston (Springer) | 2008 | doi:10.1007/978-0-8176-4795-7_12
"""

# International conferences: authors | title | conference | location | month | year | pages | doi | note
CONFS = r"""
J. Byun, H.-Y. Lee, B. M. Lee, J. Bang, B.-C. Kang | Compact Ridged Substrate Integrated Waveguide Cavity Backed Slot Antenna | IEEE International Symposium on Antennas and Propagation and USNC-URSI National Radio Science Meeting (AP-S/URSI) | Orlando, FL, USA | Jul. | 2013 | | 10.1109/APS.2013.6710689 |
B. M. Lee, J. Choi, J. Bang, B.-C. Kang | An Energy Efficient Antenna Selection for Large Scale Green MIMO Systems | IEEE International Symposium on Circuits and Systems (ISCAS) | Beijing, China | May | 2013 | 950–953 | 10.1109/ISCAS.2013.6572005 |
B. M. Lee, Y. Kim | Peak-to-Average Power Ratio Reduction Scheme in Impulse Postfix OFDM System | Twelfth International Conference on Networks (ICN) | Seville, Spain | Jan. | 2013 | 42–45 | |
J. Choi, S. Jung, J. Kim, J.-K. K. Rhee, B. M. Lee, J. Bang, B.-C. Kang | Energy Efficient Base Station Operation with Traffic-Specific Energy Consumption | IEEE International Conference on Consumer Electronics (ICCE) | Las Vegas, NV, USA | Jan. | 2013 | 7–10 | |
J. Kang, J. Kang, N. Lee, B. M. Lee, J. Bang | Minimizing Transmit Power for Cooperative Multicell System with Massive MIMO | IEEE Consumer Communications and Networking Conference (CCNC) | Las Vegas, NV, USA | Jan. | 2013 | 438–442 | 10.1109/CCNC.2013.6488480 |
B. M. Lee, J. Choi, J. Bang, B.-C. Kang | An Energy Efficient PAPR Reduction Technique for Mobile Terminals | IEEE International Conference on Consumer Electronics (ICCE) | Las Vegas, NV, USA | Jan. | 2012 | 366–367 | 10.1109/ICCE.2012.6161904 |
B. M. Lee, Y. Kim, H. R. You | A Power Boosting Factor Determination for the Impulse Sample in Impulse Postfix OFDM Systems | IEEE International Symposium on Wireless Communication Systems (ISWCS) | Reykjavik, Iceland | Oct. | 2008 | 376–380 | 10.1109/ISWCS.2008.4726081 |
B. M. Lee, H. R. You, H. B. Lee, J. J. Kim, S. H. Lee | Performance Analysis of Adjacent Channel Interference Based on Spectrum Masks in OFDM Wireless Communications | International Conference on Electronics, Information, and Communication (ICEIC) | Tashkent, Uzbekistan | Jun. | 2008 | 617–620 | |
B. M. Lee, R. J. P. de Figueiredo | Side Information Power Allocation for MIMO-OFDM PAPR Reduction by Selected Mapping | IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP) | Honolulu, HI, USA | Apr. | 2007 | III-361–III-364 | 10.1109/ICASSP.2007.366547 |
B. M. Lee, R. J. P. de Figueiredo | Nonlinear and Decision-Oriented Signal Processing for OFDM-Based Wireless Communications | IEEE Asia-Pacific Conference on Circuits and Systems (APCCAS) | Singapore | Dec. | 2006 | 980–983 | 10.1109/APCCAS.2006.342226 | special session
B. M. Lee, R. J. P. de Figueiredo | A Low Complexity Tree Algorithm for PTS-Based PAPR Reduction in Wireless OFDM | IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP) | Toulouse, France | May | 2006 | IV-301–IV-304 | 10.1109/ICASSP.2006.1660965 |
B. M. Lee, R. J. P. de Figueiredo | A Tunable Pre-Distorter for Linearization of Solid State Power Amplifier in Mobile Wireless OFDM | IEEE 7th CAS Symposium on Emerging Technologies: Circuits and Systems for 4G Mobile Wireless Communications | St. Petersburg, Russia | Jun. | 2005 | 84–87 | 10.1109/EMRTW.2005.195686 |
R. J. P. de Figueiredo, B. M. Lee | A New Pre-Distortion Approach to TWTA Compensation for Wireless OFDM Systems | 2nd IEEE International Conference on Circuits and Systems for Communications (ICCSC) | Moscow, Russia | Jun. | 2004 | | | invited plenary lecture
B. M. Lee, R. J. P. de Figueiredo | Enhanced V-BLAST Performance in MIMO Wireless Communication Systems | 2nd IEEE International Conference on Circuits and Systems for Communications (ICCSC) | Moscow, Russia | Jun. | 2004 | | |
B. M. Lee, H.-K. Lee | An Upper Bound on Pairwise Error Probability of Multiple Symbol Trellis Coded Modulation Applied to CPFSK in Slow Rician Fading Channel | International Conference on Electronics, Information, and Communication (ICEIC) | | Aug. | 2000 | 354–357 | |
"""

# Domestic conferences (pre-formatted)
DOMESTIC = r"""
G.-V. Nguyen, A. A. Puspitasari, M. C. Mayarakaca, B. M. Lee, "Quantum-enhanced joint source-channel coding for semantic image communication," CICS 2026 (IEIE & KIEE), pp. 289–290, Nov. 2026.
M. C. Mayarakaca, G.-V. Nguyen, A. A. Puspitasari, B. M. Lee, "Two-stage residual AE-DNN detection for MIMO-NOMA under CSI uncertainty," CICS 2026 (IEIE & KIEE), pp. 287–288, Nov. 2026.
A. A. Puspitasari, M. C. Mayarakaca, G.-V. Nguyen, B. M. Lee, "RIS element grouping for low-overhead TD3 control in UAV-RIS SWIPT systems," CICS 2026 (IEIE & KIEE), pp. 285–286, Nov. 2026.
B. M. Lee, S. Kim, J.-S. Lee, S.-C. Lee, "Performance of OFDM channel estimation in repeater equipped wireless systems," IEEK Summer Conference, Jun. 2009.
J. S. Lee, J. S. Park, B. M. Lee, J. Y. Kim, "Iterative decoding for a satellite broadcasting channel," KIITFE Summer Conference, pp. 309–313, Aug. 2009.
E. C. Kim, J. S. Park, S. J. Kim, B. M. Lee, Y.-C. Oh, J.-S. Lee, J. Y. Kim, "Performance analysis of FFT based pilot sensing for DTV signals," 1st CR-SDR Workshop / Europe-Korea Joint Workshop in CR, SDR, Oct. 2009.
B. M. Lee et al., "Performance of iterative clipping and filtering PAPR reduction technique in OFDM systems," IEEK Fall Conference (invited paper), vol. 31, no. 2, pp. 5–6, Nov. 2008.
K. Kim, B. M. Lee, S.-C. Lee, H. Park, "Efficient ICI cancellation for MIMO-OFDM on doubly selective channel," KICS Fall Conference, Nov. 2008.
B. M. Lee, "Peak-to-average power ratio (PAPR) reduction techniques of OFDM signals," IEEK Summer Conference (invited paper), vol. 31, no. 1, pp. 7–8, Pyeongchang, Korea, Jun. 2008.
H.-B. Lee, B. M. Lee, H.-R. You, "A study on the sampling frequency offset in OFDM receiver," KICS Summer Conference, Jeju, Korea, Jul. 2008.
H.-B. Lee, B. M. Lee, H.-R. You, "A study on next generation mobile telecommunication spectrum," KIITFE Summer Conference, pp. 166–170, Yongin, Korea, Aug. 2008.
B. M. Lee, H.-K. Lee, "Performance analysis of MTCM/CPFSK," KICS Coding and Information Theory Workshop, Dec. 2000.
"""

# Patents (pre-formatted). Granted US patents first, then US applications, then Korean patents/applications.
# US records checked on Google Patents and Korean records on KIPRIS (Nov. 2026); English titles as registered.
PATENTS_US = r"""
S.-Y. Lee, B. M. Lee, J.-Y. Lee, D. He, "Method and apparatus for configuring connection between devices in communication system," US Patent RE49,969 (reissue of US 10,477,389), May 2024.
K.-K. Lee, T.-Y. Kim, J.-Y. Seol, S.-R. Jeong, J.-S. Son, B. M. Lee, "Method for transmitting and receiving reference signal in wireless communication system," US Patent 11,108,521, Aug. 2021.
B. M. Lee, J. H. Bang, J. H. Choi, B. C. Kang, "Method and device for determining transmission power in multi-antenna communication system," US Patent 11,054,449, Jul. 2021.
K. S. Gopalan, M. M. Patil, R. Rajadurai, B. M. Lee, "Bootstrapping Wi-Fi Direct communication by a trusted network entity," US Patent 10,897,706, Jan. 2021.
K. S. Gopalan, M. M. Patil, B. M. Lee, "Method for maintaining a persistent Miracast session over wireless link," US Patent 10,630,786, Apr. 2020.
M. G. Lee, B. M. Lee, M. M. Patil, "Method and apparatus for setup of wireless communication," US Patent 10,609,581, Mar. 2020.
S.-Y. Lee, B. M. Lee, J.-Y. Lee, D. He, "Technique for supporting initial setup between connection request device and connection acceptance device," US Patent 10,595,351, Mar. 2020.
S.-Y. Lee, B. M. Lee, J.-Y. Lee, D. He, "Method and apparatus for proximal authentication of wireless electronic device," US Patent 10,462,659, Oct. 2019.
K.-K. Lee, T.-Y. Kim, J.-Y. Seol, S.-R. Jeong, J.-S. Son, B. M. Lee, "Method for transmitting and receiving reference signal in wireless communication system," US Patent 10,396,955, Aug. 2019.
M. G. Lee, B. M. Lee, H.-Y. Jun, S.-H. Han, "Multi-point content transmission method and apparatus," US Patent 10,231,227, Mar. 2019.
C. S. Kim, J. M. Choi, B. M. Lee, "Device searching method and electronic device for supporting the same," US Patent 10,225,791, Mar. 2019.
N. J. Lee, B. M. Kim, D. S. Kim, H. D. Jin, B. C. Kang, J. H. Bang, B. M. Lee, "Transmitter for supporting multimode and multiband using multiple radio frequency (RF) digital-to-analog converters (DAC) and control method of the transmitter," US Patent 9,634,696, Apr. 2017.
B. M. Lee, B. C. Kang, J. H. Bang, J. D. Byun, H.-Y. Lee, "Antenna and communication system including the antenna," US Patent 9,525,211, Dec. 2016.
J. H. Choi, B. C. Kang, J. H. Bang, B. M. Lee, "Central control apparatus and method for energy efficiency of a base station in a mobile communication system," US Patent 9,462,551, Oct. 2016.
B. M. Lee, B. C. Kang, J. H. Bang, J. H. Choi, "Method and apparatus for determining number of antennas in multiple input multiple output (MIMO) communication system," US Patent 9,344,175, May 2016.
B. M. Lee, J. K. Kang, J. H. Kang, N. J. Lee, B. C. Kang, J. H. Bang, J. H. Choi, "Method for determining transmission power in MIMO system based on cooperative transmission," US Patent 9,301,263, Mar. 2016.
B. M. Lee, B. C. Kang, J. H. Bang, J. H. Choi, "Communication device and method for enhancing energy efficiency," US Patent 9,294,382, Mar. 2016.
B. M. Lee, B. C. Kang, J. H. Bang, N. J. Lee, J. H. Choi, "Method and apparatus for reducing peak-to-average power ratio (PAPR) of orthogonal frequency division multiplexing (OFDM) signal and transmitter," US Patent 9,287,943, Mar. 2016.
B. M. Lee, J. H. Bang, N. J. Lee, J. H. Choi, "Apparatus and method for controlling power based on energy efficiency in multiple-input and multiple-output (MIMO) communication system," US Patent 9,264,911, Feb. 2016.
B. M. Lee, J. K. Kang, J. H. Kang, N. J. Lee, B. C. Kang, J. H. Bang, J. H. Choi, "Method for determining transmission power in MIMO system based on cooperative transmission," US Patent 9,078,226, Jul. 2015.
B. M. Lee, B. C. Kang, J. H. Kim, J. H. Bang, J. K. Rhee, J. H. Choi, "Method and apparatus for user scheduling in multi-user multiple input multiple output (MIMO) communication system," US Patent 8,964,681, Feb. 2015.
"""

PATENTS_US_APP = r"""
M. M. Patil, B. M. Lee, C. S. Kim, J. M. Choi, J. Y. Lee, S. Y. Lee, "Method for establishing peer to peer service session over infrastructure link," US 2020/0137153 (Appl. 16/700,767), Apr. 2020.
R. J. P. de Figueiredo, B. M. Lee, "Pre-distorter for orthogonal frequency division multiplexing systems and method of operating the same," US Patent Application 11/205,937, 2006.
"""

PATENTS_KR = r"""
B. M. Lee, T. T. An, "Deep learning-based automatic modulation classification," KR 10-3020853, Sep. 2026.
B. M. Lee, N. M. E. P. Astiti, "Hybrid-field channel estimation using a MIMO-aware patching transformer in extra-large MIMO systems," KR patent application, May 2026.
B. M. Lee, T. V. Tung, T. T. An, "Energy efficiency maximization in unmanned aerial vehicle based network," KR 10-2908464, Dec. 2025.
B. M. Lee, A. A. Puspitasari, "Twin delayed deep deterministic policy gradient (TD3) algorithm-based simultaneous wireless information and power transfer (SWIPT) for unmanned aerial vehicle (UAV)-reconfigurable intelligent surface (RIS) assisted communication system," KR 10-2874449, Oct. 2025.
B. M. Lee, M. A. K. Respati, "Integrated deep learning framework for adaptive channel state information (CSI) preprocessing, localization, and beamforming," KR patent application, Aug. 2025.
B. M. Lee, T. T. An, "Deep learning-based automatic modulation classification with low complexity," KR 10-2783589, Mar. 2025.
B. M. Lee, V. A. Nugroho, "Global navigation satellite system-aided deep learning-based beam prediction and tracking for unmanned aerial vehicle-enabled millimeter-wave communication," KR application 10-2025-0031583, Mar. 2025.
B. M. Lee, M. C. Mayarakaca, "Communication in non-orthogonal multiple access (NOMA)-based wireless sensor network (WSN) with unmanned aerial vehicle (UAV)-assisted energy harvesting (EH)," KR application 10-2024-0129002, Sep. 2024.
K. S. Gopalan, M. M. Patil, B. M. Lee, "Method for maintaining a persistent Miracast session over wireless link," KR 10-2443999, Sep. 2022.
B. M. Lee, "Method and device for transmitting downlink signal in massive MIMO communication system," KR 10-2435597, Aug. 2022.
S.-Y. Lee, B. M. Lee, J.-Y. Lee, D. He, "Electronic device and method for authenticating electronic device in near field," KR 10-2399665, May 2022.
B. M. Lee, "Apparatus and method for controlling transmission power in wireless communication system," KR 10-2392917, Apr. 2022.
H. Kim, K. Mehmood, B. M. Lee, "Mean field game framework based technique for control of transmission power for machine type communication," KR 10-2348948, Jan. 2022.
M. G. Lee, B. M. Lee, M. M. Patil, "Method and apparatus for setup of wireless connection," KR 10-2326905, Nov. 2021.
S.-Y. Lee, B. M. Lee, J.-Y. Lee, D. He, "Method and apparatus for configuring connection between devices in a communication system," KR 10-2314917, Oct. 2021.
M. G. Lee, B. M. Lee, H.-Y. Jun, S.-H. Han, "Multi-point contents transmission method and apparatus therefor," KR 10-2306604, Sep. 2021.
K.-K. Lee, T.-Y. Kim, J.-Y. Seol, S.-R. Jeong, J.-S. Son, B. M. Lee, "Scheme for transceiving reference signal in wireless communication system," KR 10-2280021, Jul. 2021.
B. M. Lee, S.-Y. Lee, J.-Y. Lee, D. He, "Scheme for supporting initial setup of enrollee apparatus and enroller apparatus," KR 10-2238407, Apr. 2021.
B. M. Lee, J. H. Bang, N. J. Lee, J. H. Choi, "Method and apparatus for controlling power considering energy efficiency in the MIMO communication system," KR 10-2200711, Jan. 2021.
B. M. Lee, "Apparatus and method for reducing PAPR using SLM," KR 10-2115074, May 2020.
B. M. Lee, B. C. Kang, J. H. Bang, N. J. Lee, J. H. Choi, "Method and apparatus for reducing peak-to-average power ratio of OFDM signal, and transmitter," KR 10-2094726, Mar. 2020.
J. H. Choi, J. K. Kang, B. M. Lee, J. H. Kang, N. J. Lee, B. C. Kang, J. H. Bang, "Method for determining transmitting power in the MIMO system based on cooperative transmitting," KR 10-2000667, Jul. 2019.
B. M. Lee, B. C. Kang, J. H. Bang, J. D. Byun, H.-Y. Lee, "Antenna and communication system comprising the same," KR 10-1982122, May 2019.
B. M. Lee, J. H. Bang, J. H. Choi, B. C. Kang, "Method and apparatus for determining transmitting power in the MIMO communication system," KR 10-1968704, Apr. 2019.
B. M. Lee, B. C. Kang, J. H. Kim, J. H. Bang, J. K. Rhee, J. H. Choi, "Method and apparatus for user scheduling in the multi user MIMO communication system," KR 10-1953244, Feb. 2019.
B. M. Lee, B. C. Kang, J. H. Bang, J. H. Choi, "Method and apparatus for determining the number of antenna in the MIMO communication system," KR 10-1932197, Dec. 2018.
N. J. Lee, B. M. Kim, D. S. Kim, H. D. Jin, B. C. Kang, J. H. Bang, B. M. Lee, "Transmitter for supporting multi-mode and multi-band using multiple radio frequency digital-analogue converters (RF DACs) and control method of the transmitter," KR 10-1872451, Jun. 2018.
B. M. Lee, B. C. Kang, J. H. Bang, J. H. Choi, "Method for enhancing energy efficiency and communication device," KR 10-1862171, May 2018.
B. M. Lee, "Apparatus and method of multi-carrier transmission system based on combination of phase rotation and clipping," KR application 10-2017-0016251, Feb. 2017.
B. M. Lee, "Method and apparatus for improving energy efficiency of communication devices through group-based phase adjustment," KR patent application, Feb. 2017.
B. M. Lee, J.-S. Lee, S.-C. Lee, J. M. Lee, B. C. Jung, D. H. Cho, "Method for improving cell performance using the feedback of precoder recommendation information in multi-cell wireless network," KR 10-1687024, Dec. 2016.
C. S. Kim, J. M. Choi, B. M. Lee, "Method for searching device and electronic device supporting the same," KR application 10-2015-0022741, Feb. 2015.
J. H. Choi, B. C. Kang, J. H. Bang, N. J. Lee, B. M. Lee, "Method of optimizing energy consumption of network and central controller of optimizing energy consumption of network," KR application 10-2013-0047900, Apr. 2013.
S. Kim, B. M. Lee, J.-S. Lee, "Method and terminal for fast restoring uplink-block effect," KR 10-1162342, Jun. 2012.
B. M. Lee, J.-S. Lee, S.-C. Lee, "Apparatus for adaptive impulse postfix OFDM transmission depending on channel conditions," KR 10-1132474, Mar. 2012.
D.-Y. Kwak, B. M. Lee, S.-Y. Hur, D.-W. Seo, S. Jeong, "Transmission and receiving method for cancellation of interference by adjacent cells in cell based wireless communication system," KR 10-1105049, Jan. 2012.
B. M. Lee, J.-S. Lee, S.-C. Lee, C. Kim, Y. H. Lee, Y.-U. Jang, "Method for high rate and low complex user scheduling using interference alignment in multi-antenna multi-transmitter multi-receiver wireless network," KR 10-1084780, Nov. 2011.
B. M. Lee, J.-S. Lee, S.-C. Lee, Y. C. Oh, S.-K. Woo, B. W. Yoon, K. J. Ha, S.-Y. Chung, D.-W. Seo, "Apparatus and method for improving receiving performance by cooperation between cells in multi-cell based wireless network," KR 10-1072635, Oct. 2011.
B. M. Lee, S. Choi, H. Go, J.-S. Lee, S.-C. Lee, "Apparatus for efficient user selection in downlink multi-user multiple-input multiple-output system," KR 10-1072636, Oct. 2011.
J. H. Choi, B. C. Kang, J. H. Bang, B. M. Lee, "Central control apparatus and method for operating based on the energy efficiency of base stations in mobile communication system," KR application 10-2011-0089969, Sep. 2011.
B. M. Lee, J.-S. Lee, S.-C. Lee, "Apparatus for reducing PAPR of OFDM signal using dynamic clipping," KR 10-1056566, Aug. 2011.
B. M. Lee, J.-S. Lee, S.-C. Lee, "Method and apparatus for reducing peak to average power ratio," KR application 10-2010-0134921, Dec. 2010.
B. M. Lee, J.-S. Lee, S.-C. Lee, "Apparatus for filtering with adaptive roll-off factor in cognitive radio system and method thereof," KR application 10-2010-0109578, Nov. 2010.
G.-T. Gil, B. M. Lee, J.-S. Lee, S.-C. Lee, "Method and apparatus of codeword feedback and user selection for multi-user MIMO systems using codebook-based precoding," KR application 10-2010-0105839, Oct. 2010.
S. Kim, B. M. Lee, J.-S. Lee, S. J. Kim, J. Y. Kim, "Spectrum sensing method for detecting DTV signal in cognitive radio system and apparatus thereof," KR application 10-2010-0083270, Aug. 2010.
B. M. Lee, H. R. You, H. B. Lee, Y. Kim, J. J. Kim, "Apparatus for determining impulse sample in transmitter and method thereof," KR 10-0964385, Jun. 2010.
B. M. Lee, S. Choi, H. Yang, J.-S. Lee, S. Kim, J. H. Kim, S. Y. Heo, J.-H. Kim, D.-Y. Kwak, "Nonlinear precoding apparatus for reducing transmitter power in multi-user MIMO system," KR application 10-2009-0071470, Aug. 2009.
H. B. Lee, B. M. Lee, H. R. You, S.-C. Lee, "Method for tracking sampling frequency offset and system for compensating sampling frequency offset using the same," KR application 10-2008-0130553, Dec. 2008.
H. B. Lee, B. M. Lee, H. R. You, S.-C. Lee, K. Park, N. Chang, J. Kang, J. Kang, "Method for deciding reduced candidate set in MIMO system," KR application 10-2008-0114812, Nov. 2008.
B. M. Lee, K. Kim, H. R. You, H. B. Lee, H. Park, S.-C. Lee, "Method for inter-carrier interference cancellation in high mobility MIMO-OFDM system," KR application 10-2008-0108948, Nov. 2008.
B. M. Lee, H. R. You, H. B. Lee, "A guard band decision method in wireless communications," KR application 10-2008-0039720, Apr. 2008.
R. J. P. de Figueiredo, B. M. Lee, "A pre-distorter for orthogonal frequency division multiplexing systems and method of operating the same," KR application 10-2006-7013612 (publ. 10-2007-0046779), May 2007.
"""

STANDARDS = r"""
S. Lee, B. M. Lee, M. Rahman, M. Patil, J. Lee, P. Lambert, "NAN based bootstrap in DPP," Wi-Fi Alliance, DPP TG, Oct. 2015.
S. Lee, B. M. Lee, K. S. Gopalan, J. Lee, "The advantages of URL redirection for Miracast R2," Wi-Fi Alliance, Display R2 TG, Jul. 2015.
J. Dougherty, P. Kafle, V. Subramaniam, K. S. Gopalan, V. Gunasekaran, B. M. Lee, "Supporting TCP mode in Miracast and switching from UDP/TCP and back," Wi-Fi Alliance, Display R2 TG, Apr. 2015.
B. M. Lee, S. Lee, K. S. Gopalan, M. Patil, D. He, J. Lee, "DPP high level signaling for initial setup," Wi-Fi Alliance, DPP TG, Mar. 2015.
B. M. Lee, "LSAS progress & plan," GreenTouch, LSAS WG, May 2013.
B. M. Lee, "LSAS: Real implementation issues & parameter optimization," GreenTouch, LSAS WG, Nov. 2012.
B. M. Lee, "LSAS: PA efficiency improvement & parameter optimization," GreenTouch, LSAS WG, Jun. 2012.
B. M. Lee, "Initial considerations of massive MIMO system," GreenTouch, LSAS WG, Jun. 2011.
B. M. Lee, B. W. Yoon, Y.-C. Oh, J.-H. Kim, J.-S. Lee, S.-C. Lee, "Functional overview of SON states," IEEE C802.16m-09/2336r1, Nov. 2009.
B. M. Lee, S. Kim, J.-S. Lee, S.-C. Lee, "A ranging procedure for ARS supporting systems—Triggered ranging (15.6.2.11.3)," IEEE C802.16m-09/2334r1, Nov. 2009.
B. M. Lee, S.-K. Woo, K.-J. Ha, J.-H. Kim, J.-S. Lee, S.-C. Lee, S.-Y. Pyun, H. Widiarti, Y. J. Kwon, D.-H. Cho, H. Lee, B. C. Jung, "Opportunistic downlink scheduling in femto ABSs," IEEE C802.16m-09/2426, Nov. 2009.
B. M. Lee, Y.-J. Tcha, J.-H. Kim, J.-S. Lee, S.-C. Lee, S.-Y. Pyun, H. Widiarti, Y. J. Kwon, D.-H. Cho, H. Lee, B. C. Jung, "SON operations from the change of interference," IEEE C802.16m-09/2429r1, Nov. 2009.
Y.-J. Tcha, B. M. Lee, S.-J. Park, S.-C. Lee, "Dynamic multicast service support for the IEEE 802.16m E-MBS," IEEE C802.16m-09/2337r3, Nov. 2009.
B. M. Lee, B.-W. Yoon, Y.-C. Oh, J.-H. Kim, J.-S. Lee, S.-C. Lee, "Text proposals on support for self-organization," IEEE C802.16m-09/1659, Sep. 2009.
I. Jung, J. Lee, R. Y. Kim, K. Ryu, S. Jung, J. Kim, E. Kim, J. Cha, B. M. Lee, et al., "Harmonized text proposal on femtocell reliability," IEEE C802.16m-09/2009r3, Sep. 2009.
B. M. Lee, Y. C. Oh, J.-H. Kim, J.-S. Lee, S.-C. Lee, S.-Y. Pyun, Y. J. Kwon, H. Widiarti, D.-H. Cho, H. Lee, B. C. Jung, "Candidate BS list indication for reliability of femto ABS," IEEE C802.16m-09/1937r1, Aug. 2009.
B. M. Lee, Y. C. Oh, J.-H. Kim, J.-S. Lee, S.-C. Lee, S.-Y. Pyun, H. Widiarti, Y. J. Kwon, D.-H. Cho, H. Lee, B. C. Jung, "LDO mode for interference management based on femto grouping," IEEE C802.16m-09/1938r1, Aug. 2009.
B. M. Lee, Y. C. Oh, J.-H. Kim, J.-S. Lee, S.-Y. Pyun, J.-M. Moon, D.-H. Cho, H. Lee, M. S. Kang, B. C. Jung, "Scanning overhead reduction based on RSSI profiles," IEEE C802.16m-09/1936r1, Aug. 2009.
B. M. Lee, D.-Y. Kwak, S. Y. Heo, Y. Tcha, J.-S. Lee, S.-C. Lee, S.-Y. Pyun, J.-Y. Kim, D.-H. Cho, M. S. Kang, H. Lee, B. C. Jung, "Blind scanning," IEEE C802.16m-09/1401, Jul. 2009.
S.-I. Kim, B. M. Lee, et al., "Proposed IEEE 802.16m SDD text on scanning initiation and unauthorized AMS control for CSG femtocells," IEEE C802.16m-09/1211, Jul. 2009.
"""

THESIS = ('B. M. Lee', 'Adaptive Pre-Distortion and Peak-to-Average Power Ratio Reduction in OFDM Wireless Communications',
          'Ph.D. dissertation, University of California, Irvine, CA, USA', 2006)

SCHOLAR = dict(citations=3416, citations_text='3,400+', citations_since2021=2735, h=32, h_since2021=27, i10=81, i10_since2021=67,
               asof='Dec. 2026', url='https://scholar.google.com/citations?user=T7lJFB0AAAAJ&hl=en')
