; === PERCEIVE: L0->L1->L2 sensory pipeline ===
; Geometry: Triangle mode (1,1) at 40.7 Hz
; The signal enters. It is irrational already.

GEO   S0, #1, #1           ; Set Chladni mode (1,1)
RSN   #0x0028              ; Resonate at 40.7 Hz
LD    S0, [INPUT+0]        ; Load raw sensor channel 0
LD    S1, [INPUT+1]        ; Load raw sensor channel 1
LD    S2, [INPUT+2]        ; Load raw sensor channel 2
MUL   W0, S0, S1           ; Cross-correlate ch0 x ch1
MUL   W1, S1, S2           ; Cross-correlate ch1 x ch2
ATT   W2, W0, W1           ; Attend: softmax gate
ATT   W3, W2, [FILTER]     ; Apply learned L2 filter
ST    [L2_OUT], W3          ; Store gated signal to L2 output
