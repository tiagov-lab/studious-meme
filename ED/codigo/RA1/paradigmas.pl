visionado(t1e1, 1200, 1200).  visionado(t1e2, 480, 1200).
visionado(t2e1, 1150, 1200).  visionado(t2e2, 1139, 1200).

terminado(E) :- visionado(E, P, D), P >= D * 0.95.
total(N) :- aggregate_all(count, terminado(_), N).
