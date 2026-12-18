CREATE TABLE Visionados (perfil TEXT, episodio TEXT, posicion INT, duracion INT);
INSERT INTO Visionados VALUES ('P1','T1E1',1200,1200),('P1','T1E2',480,1200),
  ('P1','T2E1',1150,1200),('P1','T2E2',1139,1200),('P2','T1E2',900,1200);
SELECT COUNT(*) AS terminados
FROM Visionados
WHERE perfil = 'P1' AND posicion >= duracion * 0.95;
