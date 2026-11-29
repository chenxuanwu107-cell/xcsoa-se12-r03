# Synthetic R01 → R03 → R02 walkthrough

A personal archive app must retain old read clients during an index migration. The requirements owner gives the exact compatibility promise, acceptable repair time and acceptance intent. R03 compares an in-place change and a staged new projection using the existing canonical writer. It calls out the cutover fence, old readers, reversible phase and independent restore criterion. It returns a conditional architecture decision for review.

R02 can use the affected dependency and write authority to plan an authorized sequence, and keep the actual migration and restore verification separate. If the new projection would alter what old readers see, return that decision to the requirements owner. The same note can go directly to a maintainer during standalone use. This example is synthetic and its execution is NOT_RUN.
