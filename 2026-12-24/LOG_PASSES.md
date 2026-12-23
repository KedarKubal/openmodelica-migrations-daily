# LOG_PASSES.md

## Pass 1 (Generator)
Wrote initial SingleTankLevel.mo with FOPDT plant from paper (K=51.6, Tl=9.9, tau=4.3) and continuous PI (Kp=0.05, Ki=0.008 ASSUMPTION). simulate.mos with dassl, 0-100 s, csv. reference_values.csv with 20 s settling, 0 OS, SS=1. verify.py handles settling time computation.

## Pass 2 (Verifier)
a) Equations: plant 1 DE + algebraic for e,u,delay + integ DE → unknowns match (balanced).  
b) All parameters valued with unit and source/ASSUMPTION.  
c) Units SI (s, 1).  
d) No connectors used.  
e) IC: h(0)=0, u(0)=0, integ_e(0)=0 consistent.  
f) simulate.mos matches assumed time/solver; produces result.csv via mv.  
g) Hand calc: closed-loop SS=1 predicted; settling ~20 s consistent with paper Dahlin design goal; OS=0 design goal. Does NOT exactly reproduce digital controller response (continuous approx).

## Pass 3 (Updater)
No structural changes needed; gains left as ASSUMPTION documented in MIGRATION.md. Ready for CI.
