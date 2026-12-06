# AER-7433 Aries range closure: generated tables (range_close.py)

AER-3867 model, drag factor k 1.290 (six measured points on the prototype). MTOW 3,150 lb (T), empty 1,850 lb (F), AM20T at the assumed 195 hp continuous and BSFC 0.45, critical altitude and cruise at 8,000 ft (AM-low) / 16,000 ft (AM-high); each cell reads **AM-low / AM-high**. Ranges are still air from MTOW with the taxi and climb allowance, no descent credit. All numbers are ours (E).

## 1. Every corner: speed, range, and the fuel that closes 1,000 nm at continuous power

eta is held fixed with drag held (AER-5717 reading (a)); "formula" is the stage 3 McCormick ideal x 0.85, about 0.83 here. Gal to close: usable fuel that makes 1,000 nm at continuous power from MTOW.

| Cooling | eta | KTAS, continuous | 76 gal: nm, no res / 45 min | 90 gal: nm, no res / 45 min | Gal to close, no reserve | Gal to close, 45 min | Fastest KTAS for 1,000 nm on 90 gal, no res / 45 min | Fastest on 76 gal, 45 min | 95 gal: nm, no res / 45 min | Fastest on 95 gal, 45 min |
|---|---|---|---|---|---|---|---|---|---|---|
| Raymer (stage 3) | formula | 185 / 196 | 905 / 930 ; 766 / 782 | 1,086 / 1,123 ; 947 / 975 | 83.4 / 81.1 | 94.1 / 91.8 | 184 / 196 ; 179 / 193 | 157 / 167 | 1,150 / 1,192 ; 1,011 / 1,044 | 184 / 196 |
| Raymer (stage 3) | 0.75 | 177 / 188 | 867 / 890 ; 734 / 748 | 1,041 / 1,075 ; 908 / 933 | 86.7 / 84.4 | 97.4 / 95.0 | 176 / 188 ; 167 / 180 | 144 / 150 | 1,103 / 1,142 ; 970 / 1,000 | 173 / 188 |
| Raymer (stage 3) | 0.85 | 186 / 199 | 914 / 940 ; 774 / 790 | 1,096 / 1,135 ; 956 / 985 | 82.6 / 80.3 | 93.4 / 91.1 | 186 / 198 ; 182 / 197 | 160 / 171 | 1,161 / 1,205 ; 1,021 / 1,055 | 186 / 198 |
| liquid, good duct | formula | 184 / 196 | 904 / 928 ; 765 / 781 | 1,084 / 1,121 ; 945 / 974 | 83.5 / 81.2 | 94.2 / 91.9 | 184 / 196 ; 178 / 193 | 157 / 167 | 1,149 / 1,190 ; 1,010 / 1,043 | 184 / 196 |
| liquid, good duct | 0.75 | 177 / 188 | 866 / 889 ; 733 / 747 | 1,039 / 1,074 ; 906 / 932 | 86.8 / 84.4 | 97.5 / 95.1 | 176 / 187 ; 166 / 179 | 143 / 150 | 1,102 / 1,140 ; 969 / 999 | 173 / 187 |
| liquid, good duct | 0.85 | 186 / 198 | 913 / 939 ; 773 / 790 | 1,095 / 1,133 ; 955 / 984 | 82.7 / 80.4 | 93.5 / 91.1 | 186 / 198 ; 181 / 196 | 160 / 171 | 1,160 / 1,203 ; 1,020 / 1,054 | 186 / 198 |
| liquid, poor duct | formula | 172 / 182 | 842 / 863 ; 713 / 726 | 1,011 / 1,043 ; 882 / 906 | 89.1 / 86.6 | 99.7 / 97.2 | 171 / 182 ; 161 / 173 | 141 / 147 | 1,072 / 1,108 ; 943 / 971 | 167 / 179 |
| liquid, poor duct | 0.75 | 165 / 174 | 806 / 825 ; 683 / 694 | 969 / 998 ; 845 / 867 | 92.7 / 90.1 | 103.2 / 100.6 | 161 / 174 ; 150 / 160 | 127 / - | 1,027 / 1,061 ; 903 / 929 | 156 / 167 |
| liquid, poor duct | 0.85 | 174 / 185 | 853 / 876 ; 722 / 736 | 1,024 / 1,058 ; 893 / 919 | 88.0 / 85.5 | 98.7 / 96.2 | 174 / 185 ; 164 / 177 | 145 / 153 | 1,086 / 1,124 ; 955 / 985 | 170 / 183 |

In a fastest-speed cell, the continuous-power speed (to within 1 kt: the scan steps in whole knots) means the fuel is not the limit; "-" means no speed above 120 KTAS makes it.

## 2. The physics bound of each lever

| Lever | Bound | AM-low | AM-high |
|---|---|---|---|
| Cooling | no cooling drag at all (no duct does better; Meredith thrust not credited): KTAS, 76 gal nm no res | 188, 921 | 200, 947 |
| Cooling | gal to close at continuous, no res / 45 min, with no cooling drag | 82.1 / 92.8 | 79.8 / 90.5 |
| Propeller | Froude ideal at the continuous cruise point (no real propeller reaches it) | 0.976 | 0.975 |
| Propeller | stage 3 formula (ideal x 0.85) | 0.830 | 0.829 |
| Propeller | installed eta that closes 1,000 nm on 76 gal at continuous, no reserve, stage 3 cooling | none below 0.99 | 0.985 |
| Propeller | the same, 45 min reserve | none below 0.99 | none below 0.99 |
| Propeller | the same, no reserve, poor duct | none below 0.99 | none below 0.99 |

## 3. The engine's fuel burn (an assumption, not a lever)

| BSFC, lb/hp/h | KTAS | 76 gal nm, no res / 45 min | Gal to close, no res / 45 min |
|---|---|---|---|
| 0.42 | 185 / 196 | 972 / 1,001 ; 833 / 853 | 78.0 / 75.9 ; 88.1 / 86.0 |
| 0.45 | 185 / 196 | 905 / 930 ; 766 / 782 | 83.4 / 81.1 ; 94.1 / 91.8 |
| 0.48 | 185 / 196 | 847 / 867 ; 708 / 719 | 88.7 / 86.3 ; 100.1 / 97.7 |

## 3a. At the speed floor: fuel for 1,000 nm at 161 KTAS

| Cooling | eta | Gal, no reserve | Gal, 45 min |
|---|---|---|---|
| Raymer (stage 3) | formula | 70.2 / 66.5 | 78.0 / 73.4 |
| Raymer (stage 3) | 0.75 | 77.1 / 72.4 | 85.7 / 80.0 |
| Raymer (stage 3) | 0.85 | 68.5 / 64.7 | 76.1 / 71.5 |
| liquid, good duct | formula | 70.4 / 66.6 | 78.2 / 73.6 |
| liquid, good duct | 0.75 | 77.3 / 72.5 | 85.9 / 80.2 |
| liquid, good duct | 0.85 | 68.7 / 64.8 | 76.2 / 71.6 |
| liquid, poor duct | formula | 80.6 / 74.5 | 89.6 / 82.3 |
| liquid, poor duct | 0.75 | 89.6 / 81.8 | 99.6 / 90.5 |
| liquid, poor duct | 0.85 | 78.0 / 71.9 | 86.7 / 79.5 |

## 3b. The duct requirement: largest duct loss that still makes 1,000 nm + 45 min

AM-low (the worse engine case), from MTOW. zeta is the duct's internal total-pressure loss in freestream dynamic pressures (cooling_band.py); Ve/V = sqrt(1 - zeta) is the exit velocity ratio. The good-duct end of the band is 0.35, the poor end 0.90.

| Usable gal | eta | Coolant heat, x shaft power | at 161 KTAS: zeta (Ve/V) | at 175 KTAS: zeta (Ve/V) |
|---|---|---|---|---|
| 90 | formula | 0.7 | 0.99 or more | 0.58 (0.65) |
| 90 | formula | 1.0 | 0.91 (0.30) | 0.44 (0.75) |
| 90 | 0.75 | 0.7 | 0.69 (0.55) | none (even zeta 0) |
| 90 | 0.75 | 1.0 | 0.54 (0.68) | none (even zeta 0) |
| 95 | formula | 0.7 | 0.99 or more | 0.84 (0.40) |
| 95 | formula | 1.0 | 0.99 or more | 0.68 (0.57) |
| 95 | 0.75 | 0.7 | 0.92 (0.28) | 0.26 (0.86) |
| 95 | 0.75 | 1.0 | 0.77 (0.48) | 0.19 (0.90) |

## 4. What the added fuel costs: payload at full fuel, MTOW held

Useful load is MTOW less empty, so it moves only by the tank mass. Payload with full fuel is what the fuel displaces at the same MTOW.

| Usable gal | Useful load, lb, integral (0.5-1.0 lb/gal) | Payload at full fuel, lb, integral | Useful load, lb, welded (+30-45 lb) | Payload at full fuel, welded |
|---|---|---|---|---|
| 76 (standard) | 1,300 | 844 | - | - |
| 85 | 1,291-1,296 | 781-786 | 1,255-1,270 | 745-760 |
| 90 | 1,286-1,293 | 746-753 | 1,255-1,270 | 715-730 |
| 95 | 1,281-1,290 | 711-720 | 1,255-1,270 | 685-700 |
| 100 | 1,276-1,288 | 676-688 | 1,255-1,270 | 655-670 |
| 105 | 1,271-1,286 | 641-656 | 1,255-1,270 | 625-640 |
| 110 | 1,266-1,283 | 606-623 | 1,255-1,270 | 595-610 |

## 5. CG travel of the added fuel (TCDS stations)

TCDS A11SW: fuel at +117 (17 in aft of the leading edge, 26% of the 65 in chord); gross CG band +118.5 to +121.8 (28-34% of chord). Added bay assumed at the same chordwise station (constant chord, the original tank arm; E). Shift at gross when the added fuel displaces payload one for one:

| Usable gal | Added fuel, lb | Payload removed from | CG shift at gross, in |
|---|---|---|---|
| 90 | 84 | rear seats (+147) | -0.80 |
| 90 | 84 | baggage (+174) | -1.52 |
| 95 | 114 | rear seats (+147) | -1.09 |
| 95 | 114 | baggage (+174) | -2.06 |
| 100 | 144 | rear seats (+147) | -1.37 |
| 100 | 144 | baggage (+174) | -2.61 |

Burning the added fuel, with the CG at mid-band (+120.15, E):

| Usable gal | Extra aft shift from burning the added fuel, in |
|---|---|
| 90 | +0.10 |
| 95 | +0.14 |
| 100 | +0.18 |

