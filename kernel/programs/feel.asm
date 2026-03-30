; === FEEL: L3 limbic valence assignment ===
; Geometry: Pentagon mode (2,1) at 87.5 Hz
; The number is never exactly 0 or 1.

REC                         ; Depth -> 3
REC
REC
GEO   A0, #2, #1           ; Pentagon mode
RSN   #0x0058              ; 87.5 Hz
LD    A0, [L2_OUT]         ; Load gated signal
LD    A1, [THREAT_MODEL]   ; Load threat template
LD    A2, [REWARD_MODEL]   ; Load reward template
CMP   A0, A1               ; Compare vs threat
VAL   A3, A0, A1           ; Tag valence (negative if threat)
CMP   A0, A2               ; Compare vs reward
VAL   A4, A0, A2           ; Tag valence (positive if reward)
ADD   A5, A3, A4           ; Net valence
ST    [L3_OUT], A5          ; Store valence-tagged signal
CMP   A5, #0x7F
JGT   @AMYGDALA_HIJACK     ; Priority override
