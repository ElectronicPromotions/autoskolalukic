/* =========================================================
   POSTAVKE SAJTA · Autoškola Lukić
   Ovdje se mijenjaju samo vrijednosti između navodnika.
   ========================================================= */
window.POSTAVKE = {

  // 1) FACEBOOK
  // Link na Facebook STRANICU (Page), npr. "https://www.facebook.com/autoskolalukic"
  // Kad se upiše, na stranici /novosti/ se automatski prikazuju najnovije objave sa te stranice.
  // Ako ostane prazno, prikazuju se samo objave upisane u podaci/objave.js (ili u Google tabeli ispod).
  facebookStranica: "https://www.facebook.com/profile.php?id=100063644798651",
  // Da li se objave prikazuju direktno na sajtu (Facebook prozor). Facebook ne prikazuje ovaj profil
  // na drugim sajtovima, pa stoji false: umjesto praznog prozora ide kartica sa linkom.
  // Ako profil postane Facebook STRANICA (Page), promijeniti u true.
  facebookPrikaz: false,

  // 2) GOOGLE TABELE (opcionalno, najlakše za uređivanje sa telefona)
  // Ako se ovdje upiše link na Google tabelu objavljenu kao CSV, sajt čita podatke iz nje
  // umjesto iz fajlova podaci/predavanja.js i podaci/objave.js. Uputstvo: UPUTSTVO.md
  predavanjaCSV: "",
  objaveCSV: ""
};
