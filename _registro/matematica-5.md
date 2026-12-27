# Registro delle modifiche — Matematica quinta

File per l'insegnante: raccoglie correzioni e aggiunte rispetto alla traccia manoscritta.
Non è visibile agli studenti e non è collegato dalle pagine del sito.

## Rinnovo del 27/12/2026 — appunti 5S 2026/27
Ordine delle unità 07–17 adeguato al lavoro svolto in classe (derivate prima della continuità); le altre
mantengono il numero e gli indirizzi delle pagine non cambiano. Vecchio → nuovo: 12→07, 13→08, 14→09,
15→10, 16→11, 17→12, 07→13, 09→14, 08→15, 10→16, 11→17. I titoli delle voci qui sotto hanno già il numero nuovo;
le note precedenti a questa data possono citare i numeri vecchi. Gli argomenti non svolti quest'anno restano.
- Unità 06: gerarchia degli infiniti resa schematica, esempi della traccia.
- Unità 07: riscritta (x² in 2, 4x² in x generico); figura con Δx e Δy; «funzione derivabile» sta nella 18.
- Unità 08 e 09: un esempio della traccia accanto a ogni regola; figura con cursore passata a sin x / x.
- Unità 13: condizione con i limiti sinistro e destro in formula.
- Unità 14: ricerca dei punti da controllare; esempi (x²+3)/(x−1), (x²+6x+9)/(x+3), funzione a tratti.
- Unità 15: figura del teorema dei valori intermedi.
- Unità 16: procedimento di ricerca degli asintoti.
- Unità 17: tolto il grafico probabile, che si fa con lo studio di funzione (unità 28); quattro esempi con parametri.
- Unità 18: procedimento in tre passi ed esempio |x| al posto di |x²−4|/(x−2)+2x²; classificazione invariata.
- Rettifiche alla traccia: a > 0 in aˣ e logₐx; parentesi in 1/(x²+4x)·(2x+4); II specie anche per limite laterale
  inesistente; dominio di √(x+2): x ≥ −2; 1/x² nel calcolo di m; per |x| la derivata non è definita in 0; le
  discontinuità di f′ sono punti da controllare, non sempre punti di non derivabilità.

## Calibrazione di riferimento
Circa 200 parole per pagina di traccia manoscritta. L'unità 01 è lo standard approvato:
1460 parole su 10 pagine di traccia (146/pagina).

## Unità 01 — Introduzione ai limiti
Nasce dall'accorpamento delle vecchie unità 01 e 02 (pagine 1–10 della traccia). Tutte le unità
successive sono state rinumerate di conseguenza (vecchia 03 → 02, e così via fino alla 44); gli
indirizzi delle pagine non cambiano, perché in _dati/matematica-5.json ogni unità porta ora il
campo "cartella" con il nome originale.
- Parole: 1460 su 10 pagine di traccia (1–10)
- Titolo: "Introduzione ai limiti", scelto dall'insegnante (era "Il concetto di limite").
- Revisione: tolte le due verifiche di limite tramite la definizione (quella di (2x²−6x)/(x−3) in 3 e
  quella di 1/(x−1)² in 1) e la sezione sul limite per eccesso e per difetto.

### Riscrittura in chiave intuitiva (settembre 2026)
Su richiesta dell'insegnante, che giudicava l'unità ostica come primo argomento dell'anno,
l'impianto è stato alleggerito: l'unità ora costruisce l'idea di limite sui grafici e tiene una sola
definizione formale.
- Titoletti tenuti: limite finito per x→x₀, limite destro e limite sinistro, limite infinito per
  x→x₀, limite finito per x→±∞, limite infinito per x→±∞ (uno per ogni combinazione di
  finito/infinito, come chiesto).
- Tolte tutte le definizioni formali tranne quella del limite finito per x→x₀, che resta perché
  serve alle dimostrazioni dell'unità 03 (unicità, permanenza del segno, confronto) e perché può
  essere chiesta come quesito teorico. Tolte anche le definizioni di intorno completo, intorno
  destro e intorno sinistro: la definizione superstite è scritta con δ e la condizione
  0 < |x − x₀| < δ, senza l'intorno asimmetrico con δ₁ e δ₂ che non serve nel resto del programma.
- Tolte le due sezioni sugli asintoti (verticali e orizzontali) con le relative gallerie: l'argomento
  è trattato per intero nell'unità 10, dove si impara anche a calcolarne l'equazione. Aggiornata di
  conseguenza la descrizione dell'unità in _dati/matematica-5.json.
- Aggiunta non presente nella traccia: la funzione di partenza è ora esplicita,
  f(x) = (x²+9)(x−3) / (3(x−3)), cioè la parabola (x²+9)/3 priva del punto x = 3, con limite 6.
  Serviva un esempio calcolabile per il primo grafico, che l'insegnante ha chiesto di aggiungere.
- Aggiunta: il pannello con sin x nell'ultima figura, per dire che un limite può anche non esistere.
- Figure: sei figure, tutte statiche (su richiesta sono stati tolti tutti i cursori e i pulsanti ▶
  presenti nella versione precedente). Il verso di avvicinamento è indicato da piccole frecce rosse
  appoggiate alla curva e orientate sulla tangente, calcolata numericamente.
  1. la parabola col buco in x = 3, frecce da entrambi i lati;
  2. due pannelli affiancati con ε = 0,9 e ε = 0,3: fascia verde attorno a 6 e intorno azzurro di 3,
     con δ calcolato esattamente come min(3 − √(9−3ε), √(9+3ε) − 3);
  3. due pannelli: salto in 5 (limiti unilaterali 2 e 6, f(5) = 4, limite inesistente) e stessa
     funzione con i due lati che portano entrambi a 2 pur essendo f(5) = 4;
  4. tre pannelli per il limite infinito in un punto: 1/(x−1)², −1/(x−1)², 1/(x−1);
  5. tre pannelli per il limite finito all'infinito: 2 + 3/(1+x²), arctan x, 1 + e^(−x);
  6. tre pannelli per il limite infinito all'infinito: x²/10, x³/60, sin x (limite inesistente).
- Seconda passata, su richiesta dell'insegnante, per l'uso alla lavagna:
  le didascalie sotto i pannelli sono ora sole formule, senza parole: la funzione resta in chiaro e
  i valori dei limiti stanno in un riquadro verde nascosto, che si scopre con il tasto "risultato"
  della figura o con il tasto "Mostra tutti i risultati" a inizio pagina (come nelle unità 02 e 03).
  Tolti tutti i testi che precedevano le figure dei casi: le sezioni sui limiti infiniti in un punto
  e sui limiti per x→±∞ sono ora solo titoletto e figura, e il commento che seguiva l'ultima figura
  è stato tolto. Tolto anche il commento dopo il riquadro della definizione. La definizione di
  intorno (simmetrico, di raggio δ) è stata reintrodotta nel passaggio in cui servono le due zone
  misurabili, prima della fascia ε. Nella figura della definizione il δ è ora evidenziato: due
  segmenti con freccia da 3−δ a 3 e da 3 a 3+δ, con le ascisse 3−δ e 3+δ marcate sull'asse quando
  c'è spazio.
- Impaginazione a quaderno invariata (html 165%, righe ogni 1,8rem, script di allineamento
  rilanciato da MathJax); formule in display in <p class="eq"> con riquadro azzurro.

## Unità 03, 04, 05 — annullate e da rifare (numerazione precedente)
Le prime versioni contenevano materiale non presente nella traccia: dimostrazioni complete dei
teoremi di unicità, permanenza del segno e confronto (la traccia riporta solo gli enunciati con
un disegno, alle pagine 11 e 18–19), esempi motivanti inventati, tabelle riassuntive e widget
aggiuntivi. Sono state rimosse e verranno riscritte con la calibrazione corretta.
Nella traccia l'unica dimostrazione sviluppata di questo blocco è quella di sin(x)/x tramite il
teorema del confronto, a pagina 21.

## Unità 02 — Il calcolo dei limiti
- Parole: 441 su circa 2,4 pagine di traccia equivalenti (coda di pag. 11 — sezione "Calcolo di
  limiti / Funzioni continue in x0" — più pagine 12–13).
- Spostata prima dei teoremi sui limiti, su richiesta dell'insegnante: ora è l'unità 02 e i teoremi
  sono l'unità 03. Le due pagine si scambiano solo il numero; gli indirizzi restano quelli di
  prima, perché il campo "cartella" in _dati/matematica-5.json li tiene fermi.
- Titolo accorciato da "Calcolo dei limiti e algebra dei limiti"; l'algebra resta un titoletto.
- Titoletti tenuti: sostituzione nelle funzioni continue, limiti infiniti delle funzioni
  elementari, algebra dei limiti; dentro l'ultimo restano i quattro sotto-titoli somma, prodotto,
  quoziente, potenza. Tolto il sottotitolo dell'intestazione.
- Impaginazione: riscritta a quaderno come le unità 01 e 03 di fisica-5; formule in display in
  <p class="eq">.
- Rettifica: nessuna negli enunciati. Il caso $\lim_{x\to-1}\sqrt{x}$ della traccia è segnato con
  un simbolo di "non esiste": il motivo (−1 fuori dal dominio di $\sqrt{x}$) è reso esplicito nel
  testo e ora anche nel disegno. Verificati con SymPy i limiti per sostituzione e i tre esempi di
  algebra dei limiti (somma 2+7=9, prodotto 3·2=6, potenza (−1)²=1).
- Aggiunta: nulla di contenuto nuovo. Resta la rietichettatura con $n$ dell'esponente costante
  nella regola della potenza, per evitare la collisione col simbolo $m$ già usato per $\lim g(x)$.
- Esercizi a risultato nascosto: i quattro limiti per sostituzione e gli otto limiti infiniti
  compaiono come soli quesiti, ciascuno con un tasto "risultato" che scopre la soluzione; un tasto
  a inizio pagina mostra o nasconde tutti e dodici i risultati insieme. Nessun risultato è visibile
  all'apertura della pagina.
- Figure: tolto il disegno che stava sotto i primi limiti per sostituzione e tolta la galleria
  delle funzioni elementari. Gli otto limiti infiniti sono ora su righe successive, ognuna con il
  grafico della propria funzione a fianco: il tratto rosso segna la parte di curva che si percorre
  mentre $x$ va dove chiede il limite, così il risultato si legge guardando dove finisce. Le due
  righe del logaritmo usano lo stesso grafico con il tratto rosso in punti diversi. Tolta anche la
  figura finale con le curve $f$, $g$ e $f+g$ dell'algebra dei limiti: l'unità non ha più figure
  oltre a quelle a fianco dei limiti infiniti.
- Tolti su richiesta il paragrafo introduttivo, il titoletto «Sostituzione nelle funzioni continue» e il testo che lo seguiva: la pagina comincia con il riquadro «Regola di sostituzione», seguito dal tasto «Mostra tutti i risultati». Tolleranza dello script di allineamento portata a 0,05 righe (il bordo di 1px del riquadro faceva scendere l'etichetta di una riga).

## Unità 03 — Teoremi sui limiti
- Parole: circa 500 su 3 pagine di traccia equivalenti (coda di pag. 10, pag. 11 intera, testa di
  pag. 18–20 fino all'inizio di "Limiti notevoli").
- Titolo accorciato da "Teoremi sui limiti: unicità, permanenza del segno, confronto"; l'elenco dei
  tre teoremi resta nei titoletti. In _dati/matematica-5.json il campo "cartella" tiene fermo
  l'indirizzo della pagina.
- Titoletti: teorema di unicità del limite, teorema della permanenza del segno, teorema del
  confronto, Esempio 1 ed Esempio 2. Tolto il sottotitolo dell'intestazione.
- Aggiunta su richiesta dell'insegnante: un primo esempio del teorema del confronto con x che tende
  a un punto finito. Di f non si dà l'espressione, solo la doppia disuguaglianza
  2 − x² ≤ f(x) ≤ 2 + x², da cui lim(x→0) f(x) = 2. Non è nella traccia, che per il confronto
  porta solo l'esempio all'infinito; sta prima dell'osservazione che il teorema vale anche per
  x→±∞, e l'esempio (3+cos x)/x della traccia è diventato l'Esempio 2, di solo calcolo.
- Un solo esempio è illustrato: quello grafico usa una funzione non oscillante, così il corridoio
  fra le due parabole si legge a colpo d'occhio; l'esempio con la funzione oscillante è svolto per
  iscritto, senza figura.
- Passaggi a comparsa: in tutti e due gli esempi i passaggi matematici sono scritti uno per riga,
  ciascuno con la frase che dice che cosa si sta facendo (limitare il coseno, aggiungere 3,
  dividere per x positiva, leggere i limiti dei due carabinieri, concludere). Il tasto "passo
  successivo" ne scopre uno per volta e ↺ riporta la sequenza all'inizio; all'apertura della
  pagina non se ne vede nessuno.
- Impaginazione: riscritta a quaderno come l'unità 01 e come le unità 01–03 di fisica-5; formule in
  display in <p class="eq">.
- Rettifica: nel disegno dell'unicità il ramo destro era −1,5 + 0,5·ln(x−1,6), che per x→2⁺ tende a
  −1,96 e non al −3/2 segnato dal pallino vuoto; sostituito con −3/2 + 1,2·√(x−2), che parte
  esattamente da −3/2. Verificato con SymPy: limite sinistro 1, limite destro −3/2, e
  2/x ≤ (3+cos x)/x ≤ 4/x con entrambi i bordi che tendono a 0 per x→+∞.
- Figure: sostituiti i widget Plotly con SVG disegnati da uno script interno (nessuna dipendenza da
  CDN). Tre figure: il salto in 2 per l'unicità, i due casi della permanenza del segno affiancati
  (ℓ > 0 e ℓ < 0) con l'intorno I(x₀) evidenziato, e il corridoio fra le due parabole dell'Esempio 1.
  La figura con le tre curve 2/x, (3+cos x)/x, 4/x è stata tolta.
- Comandi delle figure: solo cursori, nessun pulsante ▶. Regola stabilita dall'insegnante: in una
  figura ci va o il pulsante di avvio o il cursore, mai tutti e due. Qui il punto si muove
  trascinando il cursore. Nella permanenza del segno i due pannelli si muovono insieme e la scritta dice se la
  funzione è positiva o negativa dentro l'intorno; nel confronto scorrono le tre quote e la loro
  distanza, che si assottiglia al crescere di x.
- Nota sul confine: il teorema di unicità è disegnato in coda a pag. 10 e la dimostrazione di
  sin x/x che segue il teorema del confronto a pag. 20–21 appartiene all'unità 05 (Limiti
  notevoli): qui restano solo l'enunciato del confronto e l'unico esempio svolto prima di quella
  intestazione.
- Nessuna dimostrazione: la traccia riporta unicità, permanenza del segno e confronto come soli
  enunciati con disegno, senza dimostrarli; restano così anche qui.

- Revisione (26/09/2026, su richiesta): tolta la frase introduttiva sotto il titolo; unicità del limite ridotta all'enunciato più la frase «se limite destro e sinistro non coincidono, il limite non esiste», tolta la figura del salto (e il suo script); permanenza del segno: aggiunta prima del disegno la frase che spiega che si studia il limite per x→2 di f(x)=1,2·sin(x−0,5) e della sua opposta e che esiste un intorno di 2 in cui la funzione non cambia segno, tolte le didascalie dei due pannelli; tolti i commenti sui comandi («il tasto scopre un passaggio per volta») negli esempi 1 e 2: il testo deve poter essere copiato sul quaderno.
- Seconda revisione (26/09/2026, su richiesta): permanenza del segno con spiegazione intuitiva e presentazione dell'esempio senza scrivere le funzioni (limite per x→2 positivo o negativo, quindi intorno in cui la funzione resta positiva o negativa); confronto: spiegazione intuitiva al posto di «non ha scampo dal seguirle»; le tre varianti a un solo confronto in un riquadro, con x→±∞ scritto esplicitamente; esempio 2: spiegato che cosa si fa e perché (il coseno non ha limite, si chiude la funzione fra due funzioni senza coseno).

## Unità 04 — Forme indeterminate
- Parole: 523 su 4 pagine di traccia (14–17)
- Rettifica: nessuna sui limiti. Verificati con SymPy tutti i sette limiti: $x^4-3x^2+1\to+\infty$,
  $x-\sqrt{x^2+1}\to0$, $(1-\sin x)\tan x\to0$ in $\pi/2^-$, i tre limiti $\infty/\infty$
  ($-\infty$, $-2/3$, $0$), il limite $0/0$ in $3$ (fattorizzazione $2x^2-9x+9=(x-3)(2x-3)$
  confermata) e $x^{1/\ln x}\to e$.
- Revisione (18/09/2026): titolo confermato "Forme indeterminate"; tenuti tutti e cinque i
  titoletti (le quattro forme algebriche più quella delle forme esponenziali). Tolto il
  sottotitolo dell'intestazione.
- Rettifiche di testo: nella forma $\infty/\infty$ si diceva che, dopo il raccoglimento, "quel che
  resta tende a 1 in ciascuna parentesi", ma negli esempi le parentesi tendono ai coefficienti
  direttivi ($-2$ e $3$): ora si dice che tende a un numero finito diverso da zero. Nelle forme
  esponenziali la riscrittura $f^g=e^{g\ln f}$ è stata condizionata alla positività della base.
- Impaginazione: riscritta a quaderno come le unità 01–03; formule in display in <p class="eq">
  dentro i riquadri azzurri.
- Esercizi a comparsa: gli otto limiti svolti sono diventati quesiti nel riquadro azzurro con il
  tasto "risultato" accanto e il risultato in verde chiaro, più il tasto generale "Mostra tutti i
  risultati" a inizio pagina. Nessun risultato è visibile all'apertura.
- Passaggi a comparsa: due catene, il coniugato di $x-\sqrt{x^2+1}$ (4 passaggi) e la forma
  $\infty\cdot0$ di $(1-\sin x)\tan x$ (5 passaggi), ciascuno con la riga in grigetto che dice
  che cosa si sta facendo; "passo successivo" ne scopre uno per volta, ↺ riporta all'inizio.
- Figura: tolta su richiesta dell'insegnante. La pagina non ha più disegni: il grafico
  dell'avvicinamento a $y=-2/3$ (che aveva sostituito il vecchio widget Plotly) era decorativo,
  perché il risultato si legge dal confronto fra i gradi e non dal disegno.
- Passaggi a comparsa su tutti gli otto limiti (seconda revisione, 18/09/2026): ogni esercizio ha
  ora la propria catena di passaggi numerati, uno per riga, con la frase in grigetto che dice che
  cosa si sta facendo e la formula in un riquadro bianco, distinto dall'azzurro del quesito;
  "primo passaggio"/"passo successivo" ne scoprono uno per volta, ↺ riporta all'inizio. In più
  rispetto a prima: il raccoglimento di $x^4$, i tre casi $\infty/\infty$ (dove si vede la
  semplificazione delle potenze e il rapporto dei coefficienti direttivi), la scomposizione del
  caso $0/0$ con la verifica che $3$ annulla entrambi i trinomi, e la riscrittura esponenziale di
  $x^{1/\ln x}$.
- Aggiunta: nulla di contenuto nuovo. Resta la riga che esplicita il criterio del confronto fra i
  gradi, già presente dalla prima stesura.
- Revisione (26/09/2026, su richiesta): introduzione riscritta partendo dall'esempio lim(x²−x+2) per x→+∞ (+∞−∞ non risolvibile con l'algebra dei limiti, forma indeterminata) e poi l'elenco delle sette forme; tolto il commento sui tasti; nei capitoletti tolte le frasi di metodo iniziali, la spiegazione sta nei passaggi degli esempi (coniugato nel passo 1 dell'esempio con la radice); ∞/∞: la regola dei gradi resta come conclusione «dai tre esempi»; forme esponenziali: la formula f^g = e^(g·ln f) spostata dopo l'esempio come generalizzazione.

## Unità 05 — Limiti notevoli
- Parole: circa 420 (conteggio totale token, prosa e formule) su 4 pagine di traccia (20–23).
- Rettifica: nessuna. Verificati con SymPy tutti i sette limiti notevoli (sin x/x, (1-cos x)/x,
  (1-cos x)/x², (1+1/x)^x → e, ln(1+x)/x, (e^x-1)/x, ((1+x)^k-1)/x), l'identità
  (1-cos x)/x = sin²x/(x(1+cos x)) e la catena di disuguaglianze sin x < x < tan x per x
  piccolo positivo con verifica numerica.
- Confine rispettato: la dimostrazione di sin x/x tramite il teorema del confronto, che nella
  traccia segue immediatamente l'enunciato del teorema (pag. 18–21), è stata lasciata fuori
  dall'unità 03 e collocata qui, come da nota già presente nel registro.
- Aggiunta: nulla di contenuto nuovo. Solo le frasi che spiegano perché la funzione sin x/x è
  pari, il passaggio ai reciproci che inverte le disuguaglianze, e il cambio di variabile
  y = 1/x nel quinto limite. L'unico interattivo mostra la stretta cos x < sin x/x < 1
  chiudersi verso 1 al variare del cursore.
- Nessuna dimostrazione aggiunta per i limiti notevoli 4, 6 e 7: la traccia li presenta come
  risultati riquadrati senza sviluppo, così restano anche qui.

### Revisione (20/09/2026)
- Titolo confermato "Limiti notevoli". Tolto il sottotitolo dell'intestazione.
- Titoletti rifatti su richiesta dell'insegnante: uno per ogni limite notevole, numerato e con la
  formula nel titoletto stesso (1. sin x/x, 2. (1−cos x)/x, 3. (1−cos x)/x², 4. il numero e,
  5. ln(1+x)/x, 6. (e^x−1)/x, 7. ((1+x)^k−1)/x), più un titoletto finale "Riepilogo: i sette limiti
  notevoli". Spariti i due titoletti precedenti ("Il limite di sin x/x", "Altri limiti che ne
  derivano").
- Riquadri: ogni limite notevole chiude la propria sezione in un riquadro verde bordato
  (classe .notevole) con l'etichetta "Limite notevole n. N", come i riquadri verdi della traccia;
  in fondo il riquadro di riepilogo con tutte e sette le formule numerate. I passaggi intermedi
  restano nei riquadri azzurri .eq.
- Aggiunta rispetto alla versione precedente: la breve giustificazione del limite n. 6 per
  sostituzione t = e^x − 1 (dalla n. 5). Nella traccia il n. 6 è un risultato riquadrato senza
  sviluppo; è stata aggiunta una sola riga perché il titoletto dedicato lasciava la sezione priva
  di testo. I limiti n. 4 e n. 7 restano senza dimostrazione, come nella traccia.
- Impaginazione: riscritta a quaderno come le unità 01–04 (html 165%, righe ogni 1,8rem, script di
  allineamento rilanciato da MathJax e esteso ai nuovi riquadri .notevole e .riepilogo).
- Figure: tolto il widget Plotly (nessuna dipendenza da CDN), sostituito da due SVG disegnati da
  uno script interno, entrambi con cursore e nessun pulsante ▶.
  1. Cerchio goniometrico (figura presente nella traccia a pag. 20 e finora mancante nella pagina):
     muovendo il cursore sull'angolo x si vedono il segmento sin x (rosso), l'arco x (verde) e il
     segmento tan x (blu) con i tre valori numerici e la catena sin x < x < tan x.
  2. La stretta cos x < sin x/x < 1: curva completa di sin x/x, cos x tratteggiata in rosso e la
     retta y = 1 tratteggiata in verde; il cursore porta un punto su ciascuna delle tre curve e
     mostra il valore di sin x/x e la larghezza della stretta, che si annulla avvicinandosi a 0.
- Verifica con SymPy dei sette limiti e dell'identità (1−cos x)/x = sin²x/(x(1+cos x)); controllo
  numerico di sin x < x < tan x per x = 0,05 · 0,3 · 0,7 · 0,9 · 1,4.
- Revisione: titolo invariato (rifatta con le regole nuove). Ripristinati quattro titoletti di sezione: «Il limite di sin x/x», «I limiti con 1 − cos x» (n. 2 e 3), «Il numero e», «Logaritmi, esponenziali e potenze» (n. 5, 6, 7); introduzione di due frasi; derivazioni, passaggi e didascalie in frasi complete. Restano tolti i sette titoletti numerati e il riepilogo «Da tenere a memoria» (ripeteva i riquadri). Nessuna nuova correzione (sette limiti e identità (1−cos x)/x = sin²x/(x(1+cos x)) riverificati con SymPy); resta la scrittura $\ln\left[(1+x)^{1/x}\right]$. Figure invariate (cerchio goniometrico e stretta cos x < sin x/x < 1, entrambe con cursore). Nessun esempio, nessuna figura decorativa.
- Revisione (03/10/2026, con l'utente presente): titolo e quattro titoletti confermati. Correzioni: l'introduzione parlava dei limiti notevoli come «forme indeterminate» (sono limiti che si presentano in forma indeterminata) e diceva che tutti i limiti dopo il primo si riconducono a uno già noto (il n. 4 definisce e); il confronto per sin x/x era concluso solo per x→0⁺, aggiunta la frase sul limite sinistro per simmetria; nel passaggio ai reciproci precisato che i termini sono positivi; nel n. 6 aggiunto che per x→0 anche t→0. Sette limiti e identità riverificati con SymPy. Figura del cerchio: le etichette sui segmenti si nascondono per angoli piccoli, dove si sovrapponevano (i valori restano nella colonna a destra).
- Correzione 04/10/2026 (figura del cerchio goniometrico): raggio prolungato fino alla tangente x = 1; arco verde ridisegnato nel verso giusto, ora sovrapposto alla circonferenza.

## Unità 06 — Infinitesimi e infiniti, gerarchia, principio di sostituzione
- Parole: 649 su circa 4,5 pagine di traccia equivalenti (coda di pag. 23, dopo il limite notevole
  n.7 già coperto dall'unità 06, più le pagine 24–27 intere).
- Rettifica: nessuna. Verificati con SymPy tutti i limiti: ln(1+5x)/sin(2x) → 5/2; (ln x)^3/x^2 → 0;
  (log_2 x)^100/√x → 0; x^4/2^x → 0; x^x/e^x → +∞; e le cinque equivalenze notevoli per x→0
  (sin x ~ x, ln(1+x) ~ x, e^x−1 ~ x, 1−cos x ~ x²/2, (1+x)^k−1 ~ kx, quest'ultima con k=3/7).
- Aggiunta: una riga di chiarimento sul ruolo degli esponenti/basi nella gerarchia
  (ln x)^a < x^a < a^x < x^x (a>0 per l'esponente, a>1 per la base dell'esponenziale), assente
  nella traccia ma necessaria a rendere leggibile la disuguaglianza. Nessun esempio nuovo:
  l'unico interattivo riusa le quattro funzioni della gerarchia (ln x, x², 2^x, x^x) già disegnate
  nella traccia, mostrandone i sorpassi al crescere di x su scala logaritmica.
- Revisione: titolo invariato (rifatta il 02/10/2026 con le regole nuove). Introduzione di due frasi ripresa dal vecchio sommario; ripristinati i titoletti «Infinitesimi e loro confronto», «Il principio di sostituzione», «Infiniti e loro confronto», «Gerarchia degli infiniti» (recuperati dalla versione 3aff9db). Testo in frasi complete: definizioni, i due elenchi dei confronti (una condizione per voce, con soggetto e verbo), frase su equivalenza e sostituzione per gli infiniti, nota «solo fattori, mai addendi», legenda della gerarchia, didascalia; nell'«Esempio 1» frase che spiega la sostituzione, nell'«Esempio 2» due frasi di commento ai limiti riprese dalla traccia. Nessuna nuova correzione (i sei limiti e le equivalenze riverificati con SymPy; restano le correzioni della gerarchia con α, β, a e della didascalia del grafico). Impaginazione: formula del principio di sostituzione dentro il riquadro .def ora con il proprio riquadro azzurro; margine di una riga per i paragrafi dopo elenchi e formule. Figura invariata (gerarchia in scala logaritmica con cursore su x). Nessun esempio tolto, nessuna figura decorativa.
- Correzione 07/10/2026: tolta la frase introduttiva sotto il titolo.

## Unità 13 — Continuità in un punto e in un intervallo
- Parole: 413 su 4 pagine di traccia (28–31)
- Rettifica: nessuna. Verificato con SymPy che il dominio di $\sqrt{x+2}$ è $x\geq-2$ (soluzione di
  $x+2\geq0$) e che $\lim_{x\to-2^+}\sqrt{x+2}=0$.
- Aggiunta: una riga che collega la continuità bilatera alle due continuità unilaterali (già
  disponibile dall'unità 01 sui limiti destro e sinistro, non esplicitata nella traccia in questo
  punto ma immediata conseguenza di quanto già introdotto). Nessun esempio nuovo: l'unico
  interattivo mostra $f(x)=x^2$ con il valore in $x_0=1$ spostabile a mano, per far vedere dal vivo
  quando il punto cade sulla curva (continuità) e quando se ne stacca pur restando il limite
  invariato.
- Revisione (13/10/2026, regole 13/10): parole 326 → 198 (tabella e formule inline incluse nel conteggio). Titolo invariato. Apertura a domanda al posto della frase introduttiva; tolti i titoletti «Continuità in un punto» (ripeteva il titolo) e «Continuità in un intervallo» (sezione di una definizione); tenuti «Funzioni continue nel loro dominio» e «Proprietà delle funzioni continue». Definizioni in .def accorciate, condizioni e continuità unilaterali in elenco, tolta la frase «se anche una sola delle due condizioni non è soddisfatta…» (conseguenza dell'elenco), proprietà in elenco senza i nomi delle operazioni, composta in mezza riga; didascalie brevissime. Ipotesi mantenute (limite finito, g(x) ≠ 0, n ∈ ℕ∖{0}, f iniettiva e continua in un intervallo). Nessuna comparsa da togliere. Nessuna correzione concettuale. Figure invariate (due figure a due pannelli, grafico con cursore su c). Nessun esempio tolto, nessuna figura decorativa.

## Unità 15 — Weierstrass, valori intermedi, esistenza degli zeri
- Parole: 551 su 3 pagine di traccia (32–34)
- Rettifica: nessuna. Verificato con SymPy che $f(x)=x^3-x-1$ è continua su $\mathbb{R}$, che
  $f(1)=-1$, $f(2)=5$ e che l'unica soluzione reale dell'equazione è $\approx1{,}3247$, interna a
  $(1,2)$ come richiesto dal teorema.
- Aggiunta: un solo esempio (la traccia non ne contiene alcuno in queste tre pagine), applicando il
  teorema di esistenza degli zeri a $x^3-x-1=0$ su $[1,2]$; l'unico interattivo riusa la stessa
  funzione con un cursore sull'estremo $b$, per far vedere dal vivo quando il cambio di segno
  garantisce lo zero. Nessun quesito di maturità reale inserito: il quesito standard su questo
  teorema (Maturità 2017, quesito 9, su $\arctan x+x^3+e^x=0$) chiede anche l'unicità della
  soluzione, che richiede lo studio del segno della derivata prima, non ancora disponibile a
  questo punto del percorso (arriva nell'unità 22); un rimando in tal senso è stato aggiunto in
  coda alla pagina al posto del quesito.
- La figura che nella traccia introduce la definizione di massimo/minimo assoluto e quella che
  illustra il teorema di Weierstrass sono la stessa figura (mostrano lo stesso tipo di curva),
  perciò sono state unificate in un solo grafico invece di duplicarle.
- Revisione (13/10/2026, regole 13/10): parole 378 → 195. Pagina già a quaderno: tolta la frase «L'unità presenta…», apertura a domanda; definizione di massimo e minimo assoluto in una riga; teoremi in .def con etichetta «Teorema»; tolte le frasi esplicative (legame fra Weierstrass e valori intermedi, commento finale dell'esempio); condizione sufficiente non necessaria in .nota; esempio «Dati… Stabilire…». Ipotesi (intervallo chiuso e limitato, continuità, segni opposti agli estremi) tutte mantenute. Didascalie accorciate. Nessuna comparsa, nessuna correzione (radice ≈ 1,3247 riverificata). Figure invariate. Nessun esempio tolto, nessuna figura decorativa.

## Unità 14 — Punti di discontinuità e di singolarità
- Parole: 538 su 5 pagine di traccia (35–39)
- Rettifica: nella traccia (pag. 39), l'esempio di singolarità eliminabile su
  $f(x)=(1-x^2)/(x-1)$ assegna il valore $-1$ a $x=1$ nella funzione ridefinita, ma il limite
  calcolato subito sopra, e verificato con SymPy, vale $-2$ (da $-(x+1)$ per $x\to1$). Corretto
  silenziosamente a $-2$ nella pagina. Verificati con SymPy anche il salto dell'esempio 1
  (−6 e 1, salto 7) e i quattro limiti laterali dell'esempio 2 su $5/(x^2-1)$.
- Aggiunta: nulla di contenuto nuovo. L'unico interattivo riusa la funzione dell'esempio 3
  (il caso corretto a $-2$), con un cursore sul valore assegnato in $x=1$ per mostrare dal vivo
  quando il buco viene tappato. Le otto figure statiche in galleria riproducono a coppie
  (discontinuità/singolarità) i disegni della traccia per le tre specie; la figura a tre rami
  dopo l'esempio 2 riprende lo stesso disegno con asintoto doppio che compare in testa a pag. 38.
- Revisione (14/10/2026, regole 13/10): parole 328 → 143. Pagina già a quaderno: apertura a domanda; tolti i titoletti «Discontinuità e singolarità», «Prima specie», «Seconda specie», «Terza specie, o eliminabili» (ripetevano le etichette dei .def, ora «Prima specie», «Seconda specie», «Terza specie (eliminabile)»), restano «Esempio 1» ed «Esempio 2»; definizioni in forma condizione → nome; tolta la frase sulla differenza di dominio (ripeteva le didascalie); esempi «Dati… Classificare…» con conclusione in una riga; didascalie senza verbo. Nessuna comparsa da togliere. Nessuna correzione (limiti laterali di 5/(x²−1) in ±1 e lim (1−x²)/(x−1) = −2 riverificati). Figure invariate. Nessun esempio tolto, nessuna figura decorativa.

## Unità 16 — Asintoti verticali, orizzontali e obliqui
- Parole: 606 su circa 5,5 pagine di traccia equivalenti (coda di pag. 39, dopo l'ultimo esempio
  dell'unità 10, più le pagine 40–44 intere).
- Rettifica: nessuna. Verificati con SymPy tutti i limiti dell'esempio verticale/orizzontale su
  $f(x)=(4x^2+3)/(x^2-1)$ (asintoti $x=1$, $x=-1$, $y=4$) e dell'esempio obliquo su
  $f(x)=(3x^2-2x+1)/(x-1)$ ($m=3$, $q=1$, $y=3x+1$, e il limite $-\infty$ a sinistra), oltre alla
  distanza $f(x)-(3x+1)=2/(x-1)$ usata nell'interattivo.
- Aggiunta: nulla di contenuto nuovo. Solo la frase che distingue quando è l'ascissa e quando è
  l'ordinata a tendere all'infinito nella definizione generale di asintoto. Le quattro gallerie
  statiche riproducono le terne e coppie di schizzi della traccia (definizione generale, verticali,
  orizzontali, obliqui); l'unico interattivo mostra la distanza fra la curva e l'asintoto obliquo
  destro chiudersi verso zero al crescere di $x$.
- Nessuna dimostrazione: il teorema che dà $m$ e $q$ è riportato in traccia come solo enunciato,
  senza sviluppo; resta così anche qui.
- Revisione (14/10/2026, regole 13/10): titolo invariato. Parole 422 → 205 (sopra 200 di poco: la pagina contiene quattro definizioni, il teorema di m e q e due esempi; conteggio comprensivo dei simboli inline). Tagli: introduzione sostituita da una domanda; tolto il titoletto «Che cos'è un asintoto»; tenuti «Asintoti verticali», «Asintoti orizzontali», «Asintoti obliqui», «Esempio 1», «Esempio 2»; definizioni e casi destro/sinistro in forma caso → conseguenza; procedura di ricerca degli asintoti verticali in mezza riga; nota sull'asintoto obliquo in una frase; esempi in forma «f(x) = …, dominio … Cercare …» con conclusioni in mezza riga; tolta la frase di raccordo fra m e q. Ipotesi mantenute (m ≠ 0; teorema valido se l'asintoto esiste; f(x) → ±∞ come condizione per l'obliquo). Didascalie abbreviate; corretto un refuso nella didascalia del grafico dell'esempio 2 («obliquo ,»). Nessuna comparsa da togliere. Controllo concettuale: limiti in ±1, y = 4, m = 3, q = 1 da entrambi i lati e distanza 2/(x − 1) riverificati con SymPy, nessuna correzione. Figure invariate (undici schizzi SVG calcolati, grafico dell'esempio 2 con cursore). Nessun esempio tolto, nessuna figura decorativa.

## Unità 17 — Funzioni con parametri
- Parole: 417 su 5 pagine di traccia (45–49)
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi di entrambi gli esempi: la disparità
  di $f(x)=(x^2-1)/x$, gli zeri $\pm1$, il segno $-1<x<0 \lor x>1$, i limiti in $x=0$
  ($+\infty$ e $-\infty$), $m=1$ e $q=0$ per l'asintoto $y=x$; e per la funzione con parametro
  $y=(x^3+p)/(x+q)^2$ la soluzione $p=-1$, $q=2$, i due limiti $-\infty$ in $x=-2$ e l'asintoto
  obliquo $y=x-4$ (con $m=1$, $q=-4$).
- Aggiunta: nulla di contenuto nuovo. I sei passi dello schema sono ripresi nell'ordine della
  traccia; l'unico interattivo riusa il primo esempio ($f(x)=(x^2-1)/x$), mostrando la distanza
  fra la curva e l'asintoto obliquo chiudersi verso zero, sullo stesso modello dell'interattivo
  dell'unità 11. Nessun quesito di maturità inserito: senza le derivate, disponibili solo
  dall'unità 13, i quesiti reali sul grafico di una funzione richiedono lo studio del segno della
  derivata prima, non ancora nel bagaglio a questo punto del percorso.
- Revisione (14/10/2026, regole 13/10): titolo invariato. Parole 383 → 154. Pagina già a quaderno: introduzione di due frasi sostituita da una domanda; tolto il titoletto «La procedura in sei passi» (la procedura è nel .def «Grafico probabile in sei passi», voci brevi senza verbo, simmetrie in forma caso → conseguenza); osservazione sulle funzioni pari/dispari in mezza riga; esempi in forma «Dati: … Calcolare/Tracciare …» con righe di raccordo brevissime prima di ogni formula; frase introduttiva di «Funzioni con parametri» ridotta a una riga (titoletto tenuto: argomento distinto); didascalia accorciata. Nessuna comparsa da togliere. Controllo concettuale con SymPy: disparità, zeri ±1, segno, limiti in 0, m = 1 e termine noto 0 per (x² − 1)/x; p = −1, q = 2, limiti −∞ in −2, m = 1 e termine noto −4 per (x³ − 1)/(x + 2)²: nessuna correzione. Nell'esempio 2 il termine noto dell'asintoto non è più chiamato q (prima la lettera indicava sia il parametro sia il termine noto): resta il limite che vale −4. Figura invariata (grafico calcolato con cursore). Nessun esempio tolto, nessuna figura decorativa.

## Unità 07 — Definizione di derivata
- Parole: 450 su 4 pagine di traccia (50–53), conteggio del solo testo prosastico (formule
  escluse).
- Rettifica: nessuna. Verificati con SymPy sia il rapporto incrementale di $f(x)=x^2-x$ in
  $h+5$ e il limite $f'(3)=5$, sia il rapporto e il limite di $f(x)=4x^2$ in un punto generico,
  $4h+8x\to8x$: entrambi coincidono con i passaggi della traccia.
- Aggiunta: nulla di contenuto nuovo. Solo le frasi che spiegano perché $\Delta y/\Delta x$ è il
  coefficiente angolare della secante (sottrazione delle due equazioni di retta, già presente in
  traccia) e il collegamento fra il limite del rapporto incrementale e la pendenza della
  tangente. L'unico interattivo riusa la funzione e il punto $c=3$ del primo esempio, con un
  cursore su $h$ che fa vedere dal vivo la secante ruotare verso la tangente disegnata nella
  traccia.
- Nessun quesito di maturità: è la prima unità sulle derivate, limitata alla definizione; i
  quesiti reali su tangenti e derivate richiedono le regole di derivazione dell'unità 14 e
  arriveranno dall'unità 17 in poi.
- Revisione (15/10/2026, regole 13/10): parole 371 → 154. Titolo invariato. Tolti l'introduzione, la frase prima della barra dei risultati e i titoletti «Il rapporto incrementale» e «Funzione derivabile» (la sezione resta nel riquadro .def con etichetta); tenuti «Definizione di derivata», «Esempio 1», «Esempio 2». Apertura a domanda; rapporto incrementale in .def con la sola formula; dimostrazione della pendenza della secante in mezza riga + formula; passaggio secante → tangente, significato geometrico e notazioni in elenco caso → conseguenza; ipotesi della definizione ([a,b], c interno, limite finito) e tre condizioni di derivabilità mantenute in forma breve. Comparse tolte: tasti «risultato», «Mostra tutti i risultati», «passo successivo»/↺, attributi hidden e i due script relativi; quesito e risultato (riquadro verde) e passaggi tutti visibili, con riga grigia brevissima. Nessuna correzione concettuale (f'(3) = 5 e D(4x²) = 8x riverificati con SymPy). Impaginazione a quaderno invariata. Figura interattiva invariata (secante con cursore su h); didascalia accorciata. Nessun esempio tolto, nessuna figura decorativa.

## Unità 08 — Derivate fondamentali e regole di derivazione
- Parole: 336 su 4 pagine di traccia (54–57).
- Rettifica: nessuna. Verificati con SymPy tutte le derivate fondamentali e tutti gli esempi:
  $D(5x^8)=40x^7$, $D(-3\ln x)=-3/x$, $D(\tfrac{2}{3}\cos x)=-\tfrac{2}{3}\sin x$; le somme
  $y=x+2\sin x$ e $y=2e^x-3\cos x+1$; i prodotti $y=x\sin x$ e $y=x^3e^x$; i reciproci
  $y=1/\sin x$ e $y=5/(x^3-2)$; il quoziente $y=(3x^2-1)/(x^2+x)$, che dà $y'=(3x^2+2x+1)/(x^2+x)^2$
  come in traccia; e le derivate di $\tan x$ e $\cot x$ ($1+\tan^2x$ e $-1-\cot^2x$).
- Aggiunta: nulla di contenuto nuovo. La dimostrazione della regola del quoziente è quella
  della traccia (prodotto per il reciproco). L'unico interattivo riusa l'esempio della regola
  del prodotto, $y=x\sin x$: un cursore sposta il punto $x_0$ e mostra la retta tangente con
  pendenza uguale al valore di $f'(x_0)=\sin x_0+x_0\cos x_0$ calcolato con la regola, a
  conferma del significato geometrico visto nell'unità 13. Nessun quesito di maturità: questa
  unità è solo il repertorio di regole, senza ancora funzioni composte o studio di funzione.
- Revisione (15/10/2026, regole 13/10): parole 352 → 108. Titolo invariato. Pagina già a quaderno. Introduzione sostituita da una domanda; titoletti «Le derivate fondamentali» e «Le regole di derivazione» accorciati, tolto «Reciproco e quoziente di funzioni» (regole riunite sotto «Regole di derivazione»); tolte la frase di presentazione della tabella, la frase su ln e = 1 (ripeteva la colonna «Caso particolare») e la frase introduttiva delle regole; enunciati a parole delle cinque regole tolti (ripetevano le formule), restano le formule in .def con etichetta; dimostrazione del quoziente e derivate di tan e cot introdotte da mezza riga; spiegazioni dei passaggi brevissime. Comparse tolte: tasto «Mostra tutti i risultati», tasti «risultato», «passo successivo» e ↺, attributi hidden su risultati e passaggi, relativi script e stili: quesiti, risultati (riquadro verde) e passaggi visibili all'apertura. Ipotesi mantenute (α ≠ 0, a > 0 e a ≠ 1, f(x) ≠ 0, g(x) ≠ 0). Nessuna correzione concettuale (regole del reciproco e del quoziente, D tan x, D cot x, D logₐ x, y = x sin x e y = (3x² − 1)/(x² + x) riverificati con SymPy). Figura con cursore su x₀ invariata, didascalia accorciata. Nessun esempio tolto, nessuna figura decorativa.

## Unità 09 — Funzioni composte, funzione inversa, goniometriche inverse
- Parole: 338 su 5 pagine di traccia (58–62).
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi: le tre derivate di funzioni
  composte ($\ln(x^2+2)$, $(x^3+2x)^3$, $e^{2x+1}$), la potenza di funzione
  $(x^2+2x+7)^4$, la catena tripla $e^{(2x+1)^2}$, le derivate di arcoseno e arcocoseno
  ottenute dalla regola della funzione inversa (e il confronto con arctan e arccot della
  tabella), la derivazione logaritmica di $x^x$ e $x^{2x+1}$, e la derivata del prodotto
  triplo $x^2\ln x\,e^{2x}$.
- Aggiunta: nulla di contenuto nuovo. Solo le frasi che spiegano perché nella regola della
  catena si moltiplicano due derivate valutate in punti diversi, e perché le pendenze di $f$
  e $f^{-1}$ sono reciproche (simmetria rispetto alla bisettrice, non sviluppata come
  dimostrazione formale ma solo richiamata come idea, assente anch'essa nella traccia oltre
  al disegno implicito del ribaltamento). L'unico interattivo mostra la tangente a
  $y=\arcsin x$ con pendenza $1/\sqrt{1-x_0^2}$, la stessa formula appena derivata, e fa
  vedere la pendenza crescere senza limite avvicinandosi agli estremi del dominio. Nessun
  quesito di maturità: l'unità è un repertorio di regole di derivazione, senza ancora lo
  studio di funzione in cui questi quesiti compaiono di solito.
- Revisione (15/10/2026, regole 13/10): parole 447 → 173 (tabella compresa). Titolo invariato. Pagina già a quaderno. Tolta l'introduzione, apertura a domanda; titoletti accorciati («Funzione composta», «Funzione inversa», «Goniometriche inverse», «Funzione elevata a funzione», «Prodotto di tre funzioni»; restano «Esempio 1» ed «Esempio 2»), tenuti perché gli argomenti sono distinti; spiegazione della regola della catena ridotta a mezza riga, tolti i raccordi prima della potenza e della catena tripla; simmetria dei grafici di f e f⁻¹ in una frase; domini e codomini di arcsin e arccos in elenco (con cos y ≥ 0 e sin y ≥ 0); tolta la frase che presentava la tabella; nota e funzione elevata a funzione in una frase (condizione f(x) > 0 mantenuta); prodotto di tre funzioni ridotto alla formula; righe grigie dei passaggi accorciate. Comparse tolte: «Mostra tutti i risultati», tasti «risultato», «passo successivo»/↺, attributi hidden e i due script; quesiti, risultati e passaggi tutti visibili. Nessuna correzione (derivate di ln(x²+2), x^x, arcsin, arccos, arctan, arccot e la formula di f^g riverificate con SymPy). Figura con cursore invariata (didascalia accorciata). Nessun esempio tolto, nessuna figura decorativa.

## Unità 10 — Domini e derivate di ordine superiore
- Parole: 201 su 3 pagine di traccia (63–65), conteggio del solo testo prosastico (formule
  escluse).
- Rettifica: nessuna. Verificato con SymPy che per $f(x)=x^3-2x+1$ si ha $f'(x)=3x^2-2$,
  $f''(x)=6x$, $f'''(x)=6$, $f''''(x)=0$, come in traccia.
- Aggiunta: nulla di contenuto nuovo. Le due righe di commento sulla potenza a esponente
  variabile e sulla potenza a esponente irrazionale spiegano perché servono due condizioni
  insieme (lettura come $e^{g(x)\ln f(x)}$) e perché il segno di $\alpha$ cambia la condizione
  sulla base, cose implicite nella tabella ma non scritte a parole. Nessun interattivo: la
  pagina è una tabella di riferimento più un unico esempio, senza nulla da far vedere in modo
  dinamico che non sia già chiaro dai due esempi statici. Nessun quesito di maturità: come
  l'unità 14, questa è solo un repertorio (domini e notazione delle derivate successive), non
  ancora uno studio di funzione.
- Revisione (15/10/2026, regole 13/10): parole 298 → 151 (tabella compresa). Titolo invariato. Pagina già a quaderno. Tolta l'introduzione, apertura a domanda (k ∈ ℤ in mezza riga); tolto il titoletto «I domini delle funzioni elementari» e la frase che presentava la tabella; i due paragrafi su esponente variabile ed esponente irrazionale ridotti a quattro voci d'elenco caso → conseguenza (condizioni f(x) > 0 / f(x) ≥ 0 mantenute, esempio y = x^π tenuto); titoletto «Le derivate di ordine superiore al primo» → «Derivate di ordine superiore», raccordo «Se f′(x) è derivabile…» (ipotesi mantenuta); definizione accorciata; passaggi dell'esempio da quattro a due con righe grigie brevissime. Comparse tolte: «Mostra tutti i risultati», tasto «risultato», «passo successivo»/↺, attributi hidden, regole CSS e i due script; quesito, risultato e passaggi visibili. Nessuna correzione (derivate di x³ − 2x + 1 riverificate con SymPy). Nessuna figura. Nessun esempio tolto.

## Unità 11 — Retta tangente, retta normale, punti stazionari
- Parole: 731 su 4 pagine di traccia (66–69), conteggio del testo visibile incluse le
  formule inline (il solo testo prosastico è nettamente inferiore).
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi: $f(x)=x^2+2x$ dà $f(1)=3$,
  $f'(x)=2x+2$, $f'(1)=4$, tangente $y=4x-1$ e normale $y=-\frac14x+\frac{13}{4}$; il
  sistema di tangenza fra $f(x)=x^3-x^2-2x$ e $g(x)=x^3+x^2+\frac12$ ha come unica
  soluzione $x_0=-\frac12$, con verifica numerica del passaggio di cancellazione dei
  termini di terzo e secondo grado.
- Aggiunta: nulla di contenuto nuovo. L'unico interattivo mostra la retta tangente a
  $f(x)=x^2+2x$ al variare del punto $x_0$, la stessa costruzione appena vista nell'esempio
  numerico, resa dinamica per far vedere che la pendenza segue $f'(x_0)$. I tre schemi di
  minimo, massimo e flesso e il disegno delle due curve tangenti ridisegnano quanto già
  presente in traccia. Nessun quesito di maturità: l'unità introduce solo le equazioni di
  tangente e normale, senza ancora lo studio di funzione completo in cui questi quesiti
  compaiono di solito.
- Revisione (16/10/2026, regole 13/10): parole 454 → 185. Pagina già a quaderno: apertura a domanda (tolta la frase «Questa unità ricava…»), raccordi in mezza riga (retta per un punto, y₀ = f(x₀) e m = f'(x₀), punto stazionario, normale, curve tangenti), tolte le frasi d'introduzione dentro i .def (resta «Se f'(x₀) ≠ 0» per la normale), minimo / massimo / flesso in elenco caso → conseguenza e didascalie dei tre pannelli ridotte a «Minimo», «Massimo», «Flesso a tangente orizzontale», nota in una riga, tolte le frasi introduttive degli esempi e la conclusione dell'Esempio 2 (il risultato è nel riquadro verde), spiegazioni dei passaggi brevissime. Titoletti tenuti (argomenti distinti): «La retta tangente», «Punti stazionari», «La retta normale», «Esempio 1», «Curve tangenti fra loro», «Esempio 2». Comparse tolte: «Mostra tutti i risultati», «risultato», «passo successivo»/↺, attributi hidden, CSS relativo e i due script; quesiti, risultati e passaggi tutti visibili. Nessuna correzione (tangente y = 4x − 1, normale y = −x/4 + 13/4, tangenza in x₀ = −1/2 riverificate con SymPy). Figure con cursore invariate (didascalie accorciate). Da controllare: 185 parole (titoletti ed etichette compresi), sopra 160 per i quattro argomenti e i due esempi.

## Unità 12 — Tangenti da un punto esterno e angolo fra due curve
- Parole: 409 su 3 pagine di traccia (70–72), conteggio del testo visibile incluse le
  formule inline.
- Rettifica: la traccia scrive $\gamma=\arctan\frac67=40^\circ$ usando un segno di
  uguale; verificato con SymPy che $\arctan(6/7)\approx40{,}6^\circ$, quindi nella pagina
  ho scritto $\approx40^\circ$. Confermati con SymPy anche tutti gli altri passaggi: $c=1$
  nel primo esempio, la fattorizzazione $(x+1)(x^2-4x+7)$ con discriminante $-12<0$, e i
  valori $m_1=-1/4$, $m_2=1/2$, $\tan\gamma=6/7$.
- Aggiunta: nulla di contenuto nuovo. Le due righe introduttive di ciascuna sezione
  spiegano perché il punto di tangenza è incognito nel primo esempio (il punto dato non
  sta sul grafico) e perché l'angolo fra due curve si riduce all'angolo fra due rette (le
  tangenti nel punto comune), idee implicite nei calcoli della traccia ma non scritte a
  parole. Nessun interattivo: entrambi gli esempi sono casi singoli senza un parametro che
  la traccia fa variare. Nessun quesito di maturità: l'unità applica la retta tangente già
  introdotta, senza aggiungere strumenti nuovi verso cui orientare un quesito.
- Revisione (16/10/2026, regole 13/10): parole 308 → 149. Titolo invariato. Pagina già a quaderno. Tolta l'introduzione («Questa unità tratta…»), apertura a domanda; tolto il titoletto «Tangenti condotte da un punto esterno» (assorbito nell'apertura); metodo del punto di tangenza incognito in mezza riga + due voci d'elenco caso → conseguenza; tolte le frasi introduttive dei due esempi (il quesito è nel riquadro); righe grigie dei passaggi brevissime; angolo fra due curve in mezza riga; .def accorciato (angolo acuto e caso 1 + m₁m₂ = 0 mantenuti); didascalie accorciate. Titoletti tenuti: «Esempio 1», «Angolo formato da due curve», «Esempio 2». Comparse tolte: «Mostra tutti i risultati», tasti «risultato», «passo successivo»/↺, attributi hidden, CSS relativo e i due script; quesiti, risultati e passaggi tutti visibili. Nessuna correzione (c = 1, P(1;−3), y = −x − 2; (x + 1)(x² − 4x + 7), m₁ = −1/4, m₂ = 1/2, tan γ = 6/7, γ ≈ 40,6° riverificati con SymPy). Figure con cursore invariate. Nessun esempio tolto, nessuna figura decorativa.

## Unità 18 — Derivabilità e punti di non derivabilità
- Parole: 593 su 5 pagine di traccia (73–77), conteggio del testo visibile incluse le
  formule inline.
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi: $f'_-(0)=-1$, $f'_+(0)=+1$
  per $f(x)=|x|$; $y'=\frac13(x-1)^{-2/3}$ con limite $+\infty$ da entrambi i lati in
  $x=1$; nell'esempio $y=|x^2-4|/(x-2)+2x^2$, i due rami semplificati $2x^2-x-2$ e
  $2x^2+x+2$, il valore comune $8$ in $x=-2$, e le derivate laterali $f'_+(-2)=-9$,
  $f'_-(-2)=-7$, tutti confermati anche con derivata numerica.
- Aggiunta: nulla di contenuto nuovo. Le uniche righe oltre al calcolo spiegano perché il
  limite della derivata di $\sqrt[3]{x-1}$ è $+\infty$ da entrambi i lati (il quadrato al
  denominatore è sempre positivo) e che cosa mostra l'esempio di $|x|$ (le due derivate
  laterali non coincidono), passaggi impliciti nella traccia ma non scritti a parole. I
  tre schemi di classificazione (flesso a tangente verticale, cuspide, punto angoloso)
  ridisegnano le sei figure già presenti in traccia, con le stesse etichette. Nessun
  interattivo: la pagina è già densa di schemi statici e nessuno di essi dipende da un
  parametro che la traccia fa variare. Nessun quesito di maturità: la classificazione dei
  punti di non derivabilità compare di norma dentro uno studio di funzione completo
  (unità 29–30), non come quesito isolato a questo punto del percorso.
- Revisione (16/10/2026, regole 13/10): parole 542 → 211. Titolo invariato. Pagina già a quaderno. Tolta l'introduzione («Questa unità definisce…»), apertura a domanda; tolti i titoletti «Derivata sinistra e destra» (assorbito nell'apertura), «Flesso a tangente verticale», «Cuspide», «Punto angoloso» (i tre casi ora in elenco caso → conseguenza sotto «Classificazione dei punti di non derivabilità», nome del caso nelle didascalie dei pannelli); definizione di funzione derivabile prima dell'esempio |x|, ridotto a una riga; controesempio ∛(x−1) in mezza riga + due riquadri; procedimento in due voci brevi; tolta la frase introduttiva dell'esempio, spiegazioni dei sei passaggi brevissime; raccordo sulle secanti in una riga; didascalie accorciate. Titoletti tenuti: «Continuità e derivabilità», «Punti di non derivabilità», «Esempio», «Classificazione dei punti di non derivabilità». Comparse tolte: «Mostra tutti i risultati», «risultato», «passo successivo»/↺, attributi hidden, CSS relativo e i due script; quesito, risultato e passaggi tutti visibili. Nessuna correzione (rami 2x²−x−2 e 2x²+x+2, valore 8 in x = −2, f'₋(−2) = −7, f'₊(−2) = −9, limite +∞ per y' di ∛(x−1) in x = 1 riverificati con SymPy). Figure con cursore invariate. Nessun esempio tolto, nessuna figura decorativa. Da controllare: 211 parole (titoletti e formule inline compresi), sopra 200 per i quattro argomenti e i sei passaggi dell'esempio.

## Unità 19 — Teorema di Rolle
- Parole: 417 su circa 3 pagine di traccia (78–79 intere, più la parte iniziale di 80 e
  la parte finale di 81, secondo la ripartizione già fissata in `_dati/matematica-5.json`
  fra questa unità e l'unità 21 sul teorema di Lagrange).
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi dell'esempio: $f(-1)=f(1)=-1$,
  $f'(x)=4x^3-4x=4x(x+1)(x-1)$, radici $x=-1,0,1$.
- Aggiunta: un solo riquadro di nota, dopo l'esempio, che distingue i tre punti stazionari
  trovati algebricamente da quello garantito dal teorema (l'unico interno all'intervallo
  aperto, $x=0$): la traccia calcola le tre radici senza segnalare che due cadono sugli
  estremi, distinzione che si presta a un fraintendimento comune sulla portata della tesi.
  Nessun altro contenuto nuovo: le didascalie delle figure e le due righe sulle ipotesi
  spiegano a parole ciò che i disegni della traccia mostrano già. Nessun quesito di
  maturità: il teorema di Rolle isolato non è materia di quesito, e in questo punto del
  percorso non è ancora disponibile il teorema di Lagrange con cui viene tipicamente
  intrecciato.
- Revisione (17/10/2026, regole 13/10): parole 275 → 192. Titolo invariato. Pagina già a quaderno: tolta l'introduzione («Questa unità presenta…»), apertura a domanda; titoletti «Enunciato», «Le ipotesi sono necessarie», «Esempio», «Funzioni con derivata nulla» tenuti; osservazioni sull'enunciato e sulle ipotesi mancanti in elenco caso → conseguenza; tolta la frase introduttiva dell'esempio (consegna in una riga) e il rimando «Dai teoremi di Rolle e di Lagrange discende…»; righe dei passaggi brevissime; nota in una frase. Comparse tolte: «Mostra tutti i risultati», «risultato», «passo successivo»/↺, attributi hidden, CSS e i due script relativi (.barra-ris e .comandi tolti anche dallo script di allineamento). Nessuna correzione (SymPy: f(±1) = −1, f′ = 4x(x+1)(x−1), radici −1, 0, 1). Figure con cursore invariate (didascalie accorciate). Nessun esempio tolto, nessuna figura decorativa.

## Unità 20 — Teorema di Lagrange e sue conseguenze
- Parole: 466 su circa 2 pagine di traccia (fondo di 80, i due terzi iniziali di 81, e
  tutta la 82; il resto di 81 — Teorema 1 — era già stato pubblicato nell'unità 20, e la
  parte finale di 83 — Teorema III sulla monotonia — apre l'unità 22).
- Rettifica: nessuna. La sola verifica richiesta era di coerenza logica: derivando
  entrambi i membri di $f(x)=g(x)+k$ si ottiene $f'(x)=g'(x)$, confermato anche
  simbolicamente con SymPy (`diff(g(x)+k, x) == diff(g(x), x)`).
- Aggiunta: nulla di contenuto nuovo. La frase che collega Teorema 1 e Teorema 2 ("Il
  primo... lo abbiamo già dimostrato") richiama in una riga un risultato già pubblicato
  nell'unità 20, senza ripeterne il riquadro, così da non duplicare contenuto già
  presente sul sito. Le quattro figure ridisegnano le quattro immagini della traccia
  (interpretazione geometrica con uno e con due punti, i due controesempi sulla necessità
  delle ipotesi, il disegno di $f$ e $g$ traslate di $k$). Nessun interattivo: nessuna
  delle costruzioni dipende da un parametro che la traccia fa variare. Nessun quesito di
  maturità: il teorema di Lagrange isolato non è materia di quesito, e il suo uso più
  frequente (De L'Hôpital, unità 24) non è ancora disponibile a questo punto del
  percorso.
- Revisione (17/10/2026, regole 13/10): parole 343 → 190. Titolo invariato. Pagina già a quaderno. Tolta la frase «Questa unità presenta…», apertura a domanda; tolto il titoletto «Enunciato» (restano «Se manca un'ipotesi», «Funzioni con derivata nulla», «Funzioni con la stessa derivata»); caso Rolle e significato geometrico in elenco caso → conseguenza; ipotesi mancante e «sufficienti, non necessarie» in una frase ciascuna; tolti i raccordi «Dal teorema di Lagrange discendono…» e «La seconda conseguenza…»; Teoremi 1 e 2 in forma ipotesi → tesi (ipotesi tutte mantenute); viceversa e traslazione in una frase. Comparse: nessuna nella pagina; tolto il CSS residuo dei tasti (.btn-ris, .btn-tutti, .btn-passo, .barra-ris, .comandi, regole [hidden]) e i relativi selettori dello script di allineamento. Nessuna correzione (c = 2; c₁,₂ = (3 ∓ √3)/2; c = ±1/3 riverificati). Figure con cursore invariate (didascalie accorciate). Nessun esempio, nessuna figura decorativa.

## Unità 21 — Monotonia e segno della derivata prima
- Parole: 334 su circa 1,7 pagine di traccia (da "Teorema III" a fine pagina 83 fino a
  circa due terzi di pagina 84; il resto di 83 apparteneva già all'unità 21, e il fondo
  di 84 con l'invertibilità apre l'unità 23).
- Rettifica: nessuna. Verificati con SymPy $y'=12x^2-2x=2x(6x-1)$ per $y=4x^3-x^2+1$, gli
  zeri $x=0,\,x=1/6$ e il segno di $y'$ nei tre intervalli (positivo per $x<0$, negativo
  per $0<x<1/6$, positivo per $x>1/6$): tutto coincide con la traccia.
- Aggiunta: nulla di contenuto nuovo. La sola riga oltre l'enunciato e l'esempio spiega
  a parole che cosa fa il criterio (trasforma un confronto fra valori della funzione in
  uno studio di segno), idea implicita ma non scritta nella traccia. Un solo riquadro di
  nota sulla differenza fra disuguaglianza debole e stretta nella monotonia, distinzione
  che nella traccia compare come tabella ma senza il chiarimento sui punti isolati di
  annullamento. Nessun disegno: la traccia per questa unità non ne contiene (solo la
  tabella dei segni, resa come tabella HTML). Nessun interattivo: l'unico esempio è un
  caso singolo, senza parametro da far variare. Nessun quesito di maturità: un esercizio
  isolato di crescenza e decrescenza non compare come quesito a sé; la sua applicazione
  più ricca è dentro lo studio di funzione completo, ancora da venire.
- Revisione (17/10/2026, regole 13/10): parole 302 → 146. Titolo invariato. Pagina già a quaderno: introduzione sostituita da apertura a domanda; tolti il titoletto «Il teorema» (l'etichetta «Teorema III» basta) e la frase di commento sul confronto fra valori; Teorema III con ipotesi in mezza riga e i due casi caso → conseguenza, inverso in una riga; titoletti «Esempio» e «Senso lato e senso stretto» tenuti; frase introduttiva dell'elenco senso lato/stretto tolta, voci caso → conseguenza; .nota in una frase, mantenuta la condizione «nulla solo in punti isolati». Comparse tolte: tasto «Mostra tutti i risultati», tasto «risultato», «passo successivo»/↺, attributi hidden, relativi script e stili; risultato in riquadro verde sotto il quesito, passaggi 1–3 visibili con spiegazioni brevissime, passo 4 tolto perché ripeteva il risultato. Nessuna correzione concettuale (riverificati con SymPy y′ = 2x(6x − 1), zeri 0 e 1/6, segni + − +). Nessuna figura nella pagina, nessun esempio tolto.

## Unità 22 — Invertibilità e funzione inversa
- Parole: 364 su 4 pagine di traccia (85–88).
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi: $f'(x)=1/(2\sqrt{5-x})$,
  $\lim_{x\to-\infty}f(x)=-\infty$, $\lim_{x\to5^-}f(x)=2$, la costruzione algebrica di
  $f^{-1}(x)=-x^2+4x+1=-(x-2)^2+5$ (vertice in $(2,5)$), e la verifica incrociata
  $f(f^{-1}(x))=2-\sqrt{(x-2)^2}=2-|x-2|=x$ per $x\le2$, coerente col dominio trovato
  tramite i limiti.
- Aggiunta: un solo riquadro di nota, che ribadisce lo scambio di dominio e codominio
  fra $f$ e $f^{-1}$ — già presente nella traccia come richiamo esplicito (evidenziato
  in blu) — senza introdurre contenuto nuovo. La traccia non contiene un enunciato
  formale del criterio di invertibilità, solo l'elenco puntato delle due condizioni da
  verificare (continuità e monotonia stretta) applicato all'esempio: il riquadro
  "Criterio" in apertura formalizza in poche righe quell'elenco, senza aggiungere
  nulla che l'esempio non usi. I due grafici (di $f$ e di $f^{-1}$) ridisegnano le due
  figure della traccia con coordinate calcolate esattamente dalla funzione, invece
  degli schizzi a mano libera. Nessun interattivo: l'unico esempio non dipende da un
  parametro variabile. Nessun quesito di maturità: l'invertibilità isolata non compare
  come quesito a sé in questo punto del percorso.
- Revisione (18/10/2026, regole 13/10): parole 212 → 136. Titolo invariato. Pagina già a quaderno: tolta la frase «Questa unità mostra…», apertura a domanda; tolto il titoletto «Il criterio» (resta «Esempio»); criterio in .def in forma caso → conseguenza, con la condizione sulla monotonia stretta in mezza riga (mantenuti «in un intervallo» e «punti interni»); consegna dell'esempio in una riga; spiegazioni dei sei passaggi ridotte a poche parole; nota in una frase; didascalie accorciate. Comparse tolte: «Mostra tutti i risultati», «risultato», «passo successivo»/↺, attributi hidden su risultato e passaggi, script e CSS relativi (anche nei selettori dello script di allineamento). Nessuna correzione (f′, limiti e f(f⁻¹(x)) = x per x ≤ 2 riverificati con SymPy). Figure con cursore invariate. Un solo esempio, nessuna figura decorativa.

## Unità 23 — Teorema di Cauchy e teorema di De L'Hôpital
- Parole: 667 su 6 pagine di traccia (89–94).
- Rettifica: nessuna. Verificati con SymPy tutti e cinque gli esempi: il limite
  $(4x^2-4)/\ln x$ per $x\to1$ (risultato 8, sia diretto sia via De L'Hôpital); il
  limite $(3x+\ln x)/(2x+1)$ per $x\to+\infty$ (risultato $3/2$); il limite
  $(2x+\sin x)/(7x)$ per $x\to\pm\infty$ (risultato $2/7$ per via diretta, mentre il
  rapporto delle derivate $(2+\cos x)/7$ non ha limite, confermando che De L'Hôpital
  non è applicabile in quel caso pur non contraddicendo l'esistenza del limite
  originario); il limite $1/\sin x - 3/x$ per $x\to0^+$ (risultato $-\infty$, con
  derivata del numeratore che tende a $-2$ e del denominatore a $0^+$); il limite
  $(e^x-1)^{2x}$ per $x\to0^+$ (risultato 1, verificato anche il doppio passaggio di
  De L'Hôpital sull'esponente, con il passo intermedio $-4x/e^x\to0$).
- Aggiunta: due frasi di collegamento, nessuna delle quali introduce contenuto nuovo.
  La prima osserva che ponendo $g(x)=x$ il teorema di Cauchy si riduce al teorema di
  Lagrange (unità 21), collegamento già suggerito dalla struttura stessa delle due
  ipotesi e dalla progressione del percorso; la seconda riformula a parole, in una
  riga, che cosa fa concretamente De L'Hôpital (sostituire un limite complicato con
  quello, spesso più semplice, del rapporto delle derivate). La traccia per questa
  unità non contiene disegni: nessuna figura è stata aggiunta. Nessun interattivo:
  tutti gli esempi sono calcoli su funzioni singole, senza parametro variabile.
  Nessun quesito di maturità: i due teoremi isolati non compaiono come quesito a sé,
  e il loro impiego più ricco (dentro lo studio di funzione completo) non è ancora
  disponibile a questo punto del percorso.
- Revisione (18/10/2026, regole 13/10): parole 516 → 201 (due enunciati con ipotesi complete e due esempi: sotto 200 si toglierebbero ipotesi). Titolo invariato. Pagina già a quaderno. Tolta l'introduzione «Questa unità presenta…», apertura a domanda; enunciati in .def in forma «Ipotesi:» in elenco + «Tesi:» (tutte le ipotesi mantenute: continuità in [a;b], derivabilità in ]a;b[, g′ ≠ 0; intorno di x₀, f(x₀) = g(x₀) = 0, derivabilità escluso al più x₀, esistenza del limite di f′/g′); collegamento con Lagrange in mezza riga; tolto il titoletto «Il teorema si estende» (contenuto unito alla sezione di De L'Hôpital: limiti unilaterali e x → ±∞ ed estensione a 0 e ±∞ in elenco); forma +∞ − ∞ e metodo per 0⁰, ∞⁰, 1^∞ in forma caso → conseguenza; nota in una frase; consegne degli esempi in una riga; spiegazioni dei passaggi ridotte a poche parole. Comparse tolte: «Mostra tutti i risultati», «risultato» (2), «passo successivo»/↺ (2), attributi hidden su risultati e passaggi, script e CSS relativi (anche nei selettori dello script di allineamento). Nessuna correzione (limiti 8, 2/7, 1 e i passaggi intermedi di Esempio 2 riverificati con SymPy). Titoletti tenuti: «Teorema di Cauchy», «Teorema di De L'Hôpital», «Esempio 1», «Forme indeterminate 0⁰, ∞⁰, 1^∞», «Esempio 2». Nessuna figura, nessun esempio tolto.

## Unità 24 — Definizioni, teorema di Fermat, ricerca di massimi e minimi
- Parole: 573 su 5 pagine di traccia (95–99).
- Rettifica: nessuna. Verificati con SymPy la fattorizzazione $f'(x)=3x^2-3=3(x-1)(x+1)$,
  i punti stazionari $x=\pm1$, il segno di $f'$ sui tre intervalli (positivo per $x<-1$
  e $x>1$, negativo altrove, confermato numericamente in $x=-2,0,2$), i valori
  $f(-1)=2$ e $f(1)=-2$, e i limiti $\lim_{x\to-\infty}f(x)=-\infty$,
  $\lim_{x\to+\infty}f(x)=+\infty$: tutto coincide esattamente con la traccia.
- Aggiunta: un solo riquadro di nota, sul caso in cui il segno di $f'$ non cambia
  attorno a un punto stazionario (flesso a tangente orizzontale anziché estremo).
  Non è contenuto nuovo: la traccia stessa lo mostra a pagina 98 con lo schizzo "se
  avessi ottenuto..." accanto al segno + | +; il riquadro riformula quello schizzo con
  una mini-figura SVG e la tabella dei segni corrispondente. La figura d'apertura con i
  quattro tipi di estremo ridisegna in SVG lo schizzo di pagina 95, con etichette al
  posto delle frecce a mano libera. Nessun interattivo: l'unico esempio è un caso
  singolo, senza parametro da far variare. Nessun quesito di maturità: è la prima unità
  dell'area massimi-minimi-flessi, e la sua applicazione più ricca è dentro lo studio di
  funzione completo, ancora da venire.
- Revisione (18/10/2026, regole 13/10): parole 446 → 223 (sopra 200: quattro definizioni e il teorema di Fermat con tutte le ipotesi). Titolo invariato. Pagina già a quaderno: tolta la frase «Questa unità definisce…», apertura a domanda, titoletti «Massimi e minimi assoluti e relativi», «Teorema di Fermat» ed «Esempio» tenuti; tolta la spiegazione assoluto/relativo che ripeteva le definizioni; definizioni compattate; punti estremanti, estremi e osservazione massimo relativo/minimo relativo in elenco; criterio del segno di f′ in elenco caso → conseguenza; Fermat con ipotesi «definita in [a;b], derivabile in ]a;b[, x₀ interno» mantenute; nota in una frase; spiegazioni dei passaggi in poche parole; tolta la frase finale (ripeteva i passaggi 4–5). Comparse tolte: «Mostra tutti i risultati», «risultato», «passo successivo»/↺, hidden, script e CSS relativi. Nessuna correzione (SymPy: f′ = 3(x − 1)(x + 1), segni + − +, f(−1) = 2, f(1) = −2, limiti ∓∞). Figure invariate (didascalia accorciata). Nessun esempio tolto, nessuna figura decorativa.

## Unità 25 — Estremi di funzioni non derivabili o discontinue
- Parole: 515 su 4 pagine di traccia (100–103).
- Rettifica: nessuna. Verificati con SymPy la derivata di $|x|$ ($+1$ per $x>0$,
  $-1$ per $x&lt;0$) e i limiti $\lim_{x\to\pm\infty}|x|=+\infty$; verificati per
  sostituzione diretta (il limite simbolico su Piecewise di SymPy dava un risultato
  errato per bug noto della libreria) i valori dell'esempio finale: $f(-2)=-2$,
  $f(x)\to3$ per $x\to2^-$, $f(x)\to0$ per $x\to0^-$, $f(x)\to1$ per $x\to0^+$. Tutto
  coincide con la traccia.
- Aggiunta: nessuna. Le quattro figure dei casi di discontinuità e le due figure dei
  segni generali (estremo / flesso a tangente verticale) ridisegnano in SVG gli schizzi
  di pagina 101–102, senza aggiungere casi non presenti. Nessun interattivo: il
  contenuto è qualitativo e non ha un parametro naturale da far variare. Nessun quesito
  di maturità: gli estremi in punti singolari non compaiono come quesito isolato, e il
  loro impiego più ricco è dentro lo studio di funzione completo, ancora da venire.
- Revisione (18/10/2026, regole 13/10): parole 401 → 197 (oltre la soglia indicativa di 160 per i due argomenti distinti, tabelle dei segni e passaggi dell'esempio). Apertura a domanda; tolta l'introduzione; titoletti «Punti di non derivabilità», «Estremi di funzioni discontinue», «Esempio» tenuti; deduzioni su |x| e procedimento per le discontinuità in elenco; didascalie accorciate; tolta la frase finale che ripeteva il risultato. Comparse tolte: tasto «Mostra tutti i risultati», tasto «risultato», «passo successivo»/↺, attributi hidden, CSS e script relativi; risultato e quattro passaggi visibili con spiegazioni brevissime. Correzione: nel riquadro «Due casi possibili» il secondo caso ora dice «stesso segno sui due lati → nessun estremo; se inoltre f′ → ±∞: flesso a tangente verticale» (prima il caso «stesso segno» senza f′ infinita restava scoperto). Valori dell'esempio riverificati (f(−2) = −2, f(2) = 3, limiti 0 e 1 in x = 0). Figure invariate (|x| e esempio con cursore, due casi, quattro discontinuità). Nessun esempio tolto, nessuna figura decorativa.

## Unità 26 — Concavità, derivata seconda e flessi
- Parole: 609 su circa 4,4 pagine di traccia equivalenti (104–107 intere, più la prima metà
  di 108, fino alla conclusione dell'esempio $\sqrt[3]{x-2}$; la seconda metà di 108, che
  apre con "Ricerca di massimi, minimi e flessi con le derivate successive", appartiene
  all'unità 28).
- Rettifica: nessuna. Verificati con SymPy e per via numerica (radice cubica reale, la
  potenza frazionaria di SymPy su base negativa segue il ramo principale complesso e non è
  utilizzabile qui) tutti i passaggi: $f''=2$ e $f''=-2$ per le due paraboie di apertura;
  $f(x)=2x^3-5$ con $f'=6x^2$, $f''=12x$, flesso in $x=0$; $f(x)=4x^3-3x+1$ con
  $f'=12x^2-3$, $f''=24x$, $f'(0)=-3$, flesso obliquo; $y=\sqrt[3]{x-2}$ con
  $y'=1/(3\sqrt[3]{(x-2)^2})$, $y''=-2/(9\sqrt[3]{(x-2)^5})$, $y''>0$ per $x<2$ e $y''<0$
  per $x>2$ (verificato numericamente con derivate a differenze finite), e
  $\lim_{x\to2^\pm}y'(x)=+\infty$, che conferma il flesso verticale in $x=2$ scritto in
  traccia.
- Aggiunta: nulla di contenuto nuovo. L'unico interattivo riusa l'esempio $f(x)=2x^3-5$
  della traccia, con un cursore su $x_0$ che mostra la tangente e il valore di $f''(x_0)$
  cambiare segno attraversando il flesso in $0$, la stessa idea del disegno statico della
  traccia resa dinamica. La figura dei tre tipi di flesso (orizzontale, verticale, obliquo)
  ridisegna in SVG i tre schizzi della traccia. Nessun quesito di maturità: ho cercato
  quesiti reali isolati su concavità e flessi (non innestati in uno studio di funzione
  completo con parametri o altri strumenti) senza trovarne uno adatto al solo bagaglio di
  questa unità; un quesito di questo tipo è più naturale una volta disponibile lo studio di
  funzione completo (unità 29–30).
- Revisione (19/10/2026, regole 13/10): parole 453 → 211 (sopra 200: due esempi con sette passaggi e due tabelle dei segni). Apertura a domanda; tolto il titoletto «Concavità di una funzione» (tenuti «I tre tipi di flesso», «Esempio 1», «Esempio 2»); tolto il paragrafo che ripeteva le due parabole; criterio della concavità in .def con elenco caso → conseguenza (posizione rispetto alla tangente inclusa); punto di flesso in una riga; procedimento di ricerca ridotto a due voci; didascalie accorciate; spiegazioni dei passaggi in poche parole. Comparse tolte: «Mostra tutti i risultati», «risultato», «passo successivo»/↺, attributi hidden, CSS e script relativi: risultati e passaggi visibili. Nessuna correzione (derivate, segni e f′(0) = −3, y′ → +∞ riverificati con SymPy e numericamente). Figure invariate. Nessun esempio tolto, nessuna figura decorativa.

## Unità 27 — Derivate successive e tangente inflessionale
- Parole: 356 su circa 2,5 pagine di traccia equivalenti (seconda metà di 108, dove
  inizia "Ricerca di massimi, minimi e flessi con le derivate successive", più 109 e 110
  intere, fino alla fine dell'esempio della tangente inflessionale).
- Rettifica: nessuna. Verificati con SymPy tutti i calcoli: $f(x)=x^8-x^7+x^3$ con
  $f'=8x^7-7x^6+3x^2$, $f''=56x^6-42x^5+6x$, $f'''=336x^5-210x^4+6$, e
  $f'(0)=f''(0)=0$, $f'''(0)=6$; $f(x)=4x^3-3x+1$ con $f'(0)=-3$, $f(0)=1$ e tangente
  inflessionale $y=1-3x$.
- Aggiunta: nulla di contenuto nuovo. La figura a tre pannelli (massimo, minimo, flesso
  orizzontale) ridisegna in SVG gli schizzi di pagina 108 con le condizioni su $f'$ e
  $f''$ già scritte in traccia. Non ho ridisegnato i due pannelli di pagina 109 su flesso
  verticale e obliquo, perché la loro classificazione (stesse condizioni su $f'$ e $f''$)
  è già nella figura e nel riquadro "Classificazione" dell'unità 27: ripeterla qui sarebbe
  stata un'aggiunta di forma, non di contenuto. Nessun interattivo: il criterio delle
  derivate successive è un procedimento discreto (si deriva finché non si trova un valore
  non nullo), senza un parametro continuo naturale da mettere su un cursore. Nessun
  quesito di maturità: l'argomento, isolato dal resto dello studio di funzione, non è
  materia di un quesito a sé; il suo impiego naturale è dentro lo studio completo delle
  unità 29–30.
- Revisione (19/10/2026, regole 13/10): parole 371 → 179. Pagina già a quaderno: apertura a domanda (con le ipotesi f derivabile due volte, f′(x₀) = 0), tolti introduzione e titoletto «Massimo, minimo o flesso orizzontale»; casi f″(x₀) < 0, > 0, = 0 in elenco caso → conseguenza (didascalie ridotte a «Massimo», «Minimo», «Flesso orizzontale»); teorema in .def con ipotesi invariate e casi n pari / n dispari in due voci; procedimento in una frase; definizione della tangente inflessionale in una riga; passaggi degli esempi con spiegazioni brevissime. Titoletti «Il criterio delle derivate successive», «La tangente inflessionale», «Esempio 1», «Esempio 2» tenuti. Comparse tolte: «Mostra tutti i risultati», «risultato», «passo successivo»/↺, attributi hidden, CSS e script relativi: risultati e passaggi visibili. Nessuna correzione (f′(0) = f″(0) = 0, f‴(0) = 6; f″ = 24x, f′(0) = −3, f(0) = 1 riverificati con SymPy). Figure invariate. Nessun esempio tolto, nessuna figura decorativa.

## Unità 28 — Schema generale in otto passi
- Parole: 408 su 4 pagine di traccia (111–114).
- Rettifica: nessuna. Verificati con SymPy le derivate e gli zeri dell'esempio
  $f(x)=x-x^3$: $f'(x)=1-3x^2$, zeri $x=\pm1/\sqrt3$, con $f(\pm1/\sqrt3)=\pm2\sqrt3/9
  \approx\pm0{,}385$ (arrotondato a $\pm0{,}4$ in traccia); $f''(x)=-6x$, zero $x=0$,
  segno concorde con lo schizzo (concavità verso l'alto per $x<0$, verso il basso per
  $x>0$).
- Aggiunta: nulla di contenuto nuovo. Ho reso la lista degli otto passi con una
  numerazione a cerchietti invece del semplice "1) 2) 3)..." della traccia, per
  leggibilità, ma i passi e il loro contenuto sono esattamente quelli della traccia. La
  figura dell'esempio ridisegna in SVG lo schizzo di pagina 114 (grafico con zeri in
  $-1,0,1$, punti di massimo e minimo con $y\approx\pm0,4$, schema di segno di $f'$).
  Nessun interattivo: questa unità è un elenco procedurale di controllo, non una
  costruzione che varia con un parametro.
- Revisione (20/10/2026, regole 13/10): parole 351 → 163. Pagina mai revisionata: impaginazione a quaderno (stile e aiuto Piano dell'unità 27), tolti sommario, titoletto «I passi» e rimando «Riprendiamo … per illustrare il passo 8»; apertura a domanda; otto passi in elenco numerato di una voce ciascuno (caso → conseguenza), asintoti in .def con m e q in una .eq; esempio con quesito, risultato in verde, tre passi (derivate, zeri di f′, tabella dei segni di f′ e f″). Correzioni (SymPy): asintoto verticale in forma compatta con «basta uno dei limiti unilaterali»; asintoto obliquo con m ≠ 0 e q finiti; «f(±1/√3) = ±2√3/9 (minimo e massimo)» → massimo in 1/√3, minimo in −1/√3. Figura sbagliata (tracciato a mano che si richiudeva ad anello, massimo e minimo disegnati in x = ±1 e scambiati di segno) rifatta da script: grafico calcolato di x − x³ con massimo, minimo, flesso e cursore su x (valori di f′, f″, parola verde su minimo, massimo, flesso). Nessuna comparsa da togliere, nessun esempio tolto, nessuna figura decorativa.

## Unità 29 — Studio completo svolto: f(x) = x − x³
- Parole: 468 su 3 pagine di traccia (115–117).
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi: $f'(x)=1-3x^2$ con zeri
  $x=\pm1/\sqrt3$ e $f(\pm1/\sqrt3)=\pm2\sqrt3/9\approx\pm0{,}385$ (arrotondato a
  $\pm0{,}4$, come in traccia); $f''(x)=-6x$, zero $x=0$, $f'(0)=1$, tangente
  inflessionale $y=x$; limiti $\lim_{x\to\pm\infty}f(x)=\mp\infty$ e
  $\lim_{x\to+\infty}f(x)/x=-\infty$, quindi nessun asintoto orizzontale né obliquo,
  coerente con la traccia. Confermata anche la tabella dei segni di $x(1+x)(1-x)$.
- Aggiunta: un quesito d'esame (punto 5 della struttura richiesta per la matematica di
  quinta), rimandato esplicitamente dalle unità 27 e 28 a "quando sarà disponibile lo
  studio di funzione completo (29–30)". Ho scelto il quesito 1 del questionario di
  Esame di Stato 2019, sessione ordinaria, liceo scientifico (fonte: testo ufficiale
  del questionario, riportato anche su matematica.it a cura di L. Tomasi), perché
  richiede solo strumenti già disponibili a questo punto del percorso: ricostruzione di
  una funzione razionale da asintoti e intersezioni, derivata con la regola del
  quoziente, massimi e minimi relativi dal segno di $f'$. Verificato con SymPy:
  $f(x)=(5x^2-12x)/(x^2-9)$, $f'(x)=6(x-6)(2x-3)/(x^2-9)^2$, massimo relativo in
  $x=3/2$ con $f(3/2)=1$, minimo relativo in $x=6$ con $f(6)=4$, in accordo con la
  soluzione ufficiale. Nessuna figura nuova: il grafico completo della funzione
  dell'unità resta quello già disegnato nell'unità 29, qui solo richiamato a parole;
  nessun interattivo, perché la pagina è un elenco di calcoli su un caso già fissato,
  senza un parametro naturale da variare.
- Revisione (20/10/2026, regole 13/10): parole 346 → 172 (di cui circa 55 nel testo citato del quesito d'esame). Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 28), tolti sommario, sette titoletti di passo (ora passi numerati con riga grigia e formula) e il rimando al grafico dell'unità precedente; tabelle dei segni in stile quaderno; quesito d'esame tenuto con testo in .def, soluzione in quattro passi e risultato in riquadro verde. Nessuna correzione (SymPy: zeri di f′, f(±1/√3) = ±2√3/9, limiti, f″; quesito: f′, segno, f(3/2) = 1, f(6) = 4). Nessuna figura (la pagina non ne aveva).

## Unità 30 — Primitive, integrale indefinito, proprietà
- Parole: 306 su 3 pagine di traccia (118–120).
- Rettifica: nessuna. Verificati con SymPy $D(x^2+C)=2x$, $D(x^2+2)=2x$, $D(x^2+12)=2x$ e
  $D(\sin x+C)=\cos x$, in accordo con la traccia.
- Aggiunta: nulla di contenuto nuovo. La figura a tre insiemi annidati (integrabili,
  continue, derivabili) ridisegna in SVG lo schema di pagina 120, riusando la stessa
  coppia di ellissi già impiegata per continue/derivabili nell'unità 19, con
  un'ellisse esterna in più per le integrabili. Il riquadro "Attenzione" riporta le
  due uguaglianze di prodotto e quoziente barrate in rosso nella traccia, presentate
  come ciò che NON vale: è materiale già presente, solo reso in prosa. Nessun
  interattivo: l'unità è fatta di sole definizioni e proprietà, senza un oggetto che
  vari con un parametro. Nessun quesito di maturità: l'unità introduce solo notazione
  e proprietà generali, senza calcolo di un integrale specifico su cui costruirne uno.
- Revisione (20/10/2026, regole 13/10): parole 176 → 103. Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 29), tolti sommario e frasi di commento; apertura a domanda, D(x²) = D(x²+2) = D(x²+12) = 2x in .eq, definizioni di primitiva, integrale indefinito e funzione integrabile in .def, proprietà delle primitive e continuità → integrabilità in elenco, linearità in .def rosso, nota su prodotto e quoziente in una frase. Correzioni (verificate con SymPy): «tutte le primitive sono F + C» precisato «in un intervallo»; linearità ∫k f = k∫f con k ≠ 0 (per k = 0 si avrebbe C = 0); continuità «condizione sufficiente, non necessaria». Figura dei tre insiemi annidati rifatta da script (didascalia accorciata). Nessuna comparsa, nessun esempio tolto, nessuna figura decorativa.

## Unità 31 — Integrali immediati
- Parole: 237 su 3 pagine di traccia (121–123).
- Rettifica: nessuna. Verificati con SymPy tutti gli integrali della tavola e i sette
  esempi svolti: $\int\sqrt{x^3}\,dx=\tfrac{2}{5}\sqrt{x^5}+C$, $\int 2x^3\,dx=x^4/2+C$,
  $\int(3x^2+2)/x\,dx=\tfrac32x^2+2\ln|x|+C$, $\int(2e^x+5^x)\,dx=2e^x+5^x/\ln5+C$,
  $\int(3\sin x-4/\cos^2x)\,dx=-3\cos x-4\tan x+C$, e
  $\int(1/(3\sqrt{1-x^2})+7/(1+x^2))\,dx=\tfrac13\arcsin x+7\arctan x+C$: tutti
  coincidono con la traccia.
- Aggiunta: nulla di contenuto nuovo. La tavola raccoglie in una sola tabella (stesso
  formato `.tabellina` già usato nell'unità 14 per le derivate) le dodici formule
  boxate in verde nella traccia, comprese le due righe di arccos e arccot presentate
  come "segno opposto" delle righe di arcsin e arctan, così come compaiono affiancate
  nella traccia. Il riquadro "Attenzione" spiega solo perché arccos e arccot non sono
  formule indipendenti, un chiarimento implicito nella disposizione della traccia.
  Nessun disegno: l'unità è una tavola di formule senza schemi. Nessun interattivo:
  non c'è un parametro naturale da far variare. Nessun quesito di maturità: l'unità è
  strumentale (tavola di consultazione), come già l'unità 14 con le derivate.
- Revisione (20/10/2026, regole 13/10): parole 260 → 91. Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 30), tolti sommario, titoletto «La tavola» e frasi di commento; tavola in .def a due colonne (integrale = risultato, condizione) con righe alte due righi; spiegazione di ln|x| ridotta a una frase e una .eq; nota in una frase. Correzioni (SymPy): nella nota «arccos x e arccos x + C differiscono da −arcsin x + C» → arccos x = π/2 − arcsin x e arccot x = π/2 − arctan x; aggiunta la condizione a > 0, a ≠ 1 per ∫aˣ dx. Esempi da sette a due (tenuti ∫(3x²+2)/x dx e quello con arcsin e arctan); tolti ∫x² dx, ∫√(x³) dx, ∫2x³ dx, ∫(2eˣ+5ˣ) dx, ∫(3 sin x − 4/cos²x) dx. Nessuna figura, nessuna comparsa.

## Unità 32 — Integrali di funzioni composte
- Parole: 243 su 1,4 pagine di traccia (124, e la parte superiore di 125 fino agli esempi
  di tangente e cotangente incluso).
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi: $D[(\sin x)^5/5]=(\sin x)^4\cos x$
  (da cui l'errore evidenziato in rosso nella traccia, dove $(\sin x)^5/5$ viene proposto e
  poi scartato come primitiva di $(\sin x)^4$ da solo); $\int 3x^2(x^3+2)^2\,dx=(x^3+2)^3/3+C$
  (derivata verificata uguale a $3x^2(x^3+2)^2$); $\int(2x-3)^2\,dx=(2x-3)^3/6+C$ (derivata
  uguale a $(2x-3)^2$); $\int\tan x\,dx=-\ln|\cos x|+C$ e $\int\cot x\,dx=\ln|\sin x|+C$
  (derivate uguali a $\tan x$ e $\cot x$ rispettivamente, fuori dai punti di annullamento
  di seno e coseno). Tutto coincide con la traccia.
- Aggiunta: nulla di contenuto nuovo. Il riquadro "Attenzione" ripropone l'errore già
  presente nella traccia (barrato in rosso) come esempio guida, invece di limitarsi a
  descriverlo: è lo stesso materiale, solo introdotto per primo perché è il punto di
  partenza del ragionamento nella traccia stessa. Non ho incluso l'inizio del paragrafo
  "Integrazione per sostituzione" che compare in fondo a pagina 125: appartiene
  all'unità 35, che lo tratta per intero. Nessun disegno: la traccia non ne contiene.
  Nessun interattivo: non c'è un parametro naturale da far variare, sono esempi puntuali
  di riconoscimento di struttura. Nessun quesito di maturità: l'unità introduce solo la
  tecnica del riconoscimento $f'(x)\cdot g(f(x))$ su casi elementari, senza un problema
  autosufficiente a questo livello.
- Revisione (21/10/2026, regole 13/10): parole 169 → 95. Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 31), tolti sommario e titoletto «Esempi»; apertura a domanda sull'errore ∫(sin x)⁴ dx ≠ (sin x)⁵/5 + C, nota ridotta a una frase e una .eq; regola generale in .def rosso ∫g(f(x))·f'(x) dx = G(f(x)) + C con i due casi usati nella pagina (potenza con α ≠ −1, f'/f → ln|f| con f(x) ≠ 0); aggiustamento della costante in una frase. Esempi da quattro a due: Esempio 1 ∫(2x−3)² dx, Esempio 2 ∫tan x dx e ∫cot x dx (stesso procedimento, due .eq); tolto ∫3x²(x³+2)² dx; tolta la riga ripetuta ∫tan x dx = −ln|cos x| + C. Correzioni: nessuna (verificati con SymPy D[(sin x)⁵/5], (2x−3)³/6, −ln|cos x|, ln|sin x|). Nessuna comparsa, nessuna figura.

## Unità 33 — Integrazione per parti
- Parole: 228 su 2 pagine di traccia (126–127).
- Rettifica: nessuna. Verificati con SymPy entrambi gli esempi: $D[(x^2/2)\ln x - x^2/4] =
  x\ln x$ e $D[x\ln x - x] = \ln x$, in accordo con la traccia.
- Aggiunta: nulla di contenuto nuovo. La derivazione della formula dalla regola del
  prodotto è quella della traccia, così come i due esempi $\int x\ln x\,dx$ e
  $\int\ln x\,dx$. Non ho riportato la tabellina f/g/f'/g' della traccia in forma di
  tabella, ma inline nel testo: stesso contenuto, un formato più compatto. Nessun
  disegno: la traccia non ne contiene. Nessun interattivo: sono due esempi puntuali
  di una tecnica, senza un parametro naturale da variare. Nessun quesito di maturità:
  l'unità introduce solo la tecnica su casi elementari, come già le unità 31-33.
- Revisione (21/10/2026, regole 13/10): parole 162 → 82. Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 32), tolti sommario e titoletto «Esempi»; apertura a domanda; derivata del prodotto e sua integrazione in due .eq con frasi di raccordo, formula in .def rosso, scelta dei fattori in elenco caso → conseguenza; esempi titolati «Esempio 1» (∫x ln x dx) ed «Esempio 2» (∫ln x dx), ciascuno con una .eq. Correzioni: aggiunta l'ipotesi «f e g derivabili, a derivata continua» (verificati con SymPy D[(x²/2)ln x − x²/4] = x ln x e D[x ln x − x] = ln x). Nessuna comparsa, nessuna figura.

## Unità 34 — Integrazione per sostituzione
- Parole: circa 100 su 0,5 pagine di traccia (la metà inferiore di pagina 125, dopo
  gli integrali di tangente e cotangente dell'unità 33 e prima dell'inizio
  dell'integrazione per parti a pagina 126).
- Rettifica: nessuna. Verificato con SymPy l'unico esempio della traccia: con la
  sostituzione $t=\sqrt x$, $x=t^2$, $dx=2t\,dt$, si ha
  $\int\frac{1}{1+\sqrt x}\,dx=2\sqrt x-2\ln(\sqrt x+1)+C$; la derivata di questa
  primitiva, semplificata, coincide con $1/(1+\sqrt x)$. Coincide con la traccia.
- Aggiunta: nulla di contenuto nuovo. La traccia contiene solo il titolo e questo
  unico esempio svolto, senza una formula generale del cambio di variabile: la pagina
  segue lo stesso taglio, con il solo esempio commentato passo per passo. Nessun
  disegno: la traccia non ne contiene. Nessun interattivo: un solo esempio puntuale
  non offre un parametro naturale da far variare. Nessun quesito di maturità: l'unità
  è troppo breve e circoscritta a un'unica tecnica su un caso elementare.
- Revisione (21/10/2026, regole 13/10): parole 125 → 61. Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 33), tolto il sommario; apertura a domanda; il procedimento del sommario in elenco numerato di quattro passi (porre t, riscrivere x e dx, integrare in t, tornare a x); esempio con dati e sostituzione in una riga, passaggi in una .eq e ritorno alla variabile x in una seconda .eq; tenuto il titoletto «Esempio». Correzioni: esplicitata la condizione x ≥ 0 richiesta da t = √x (per t ≥ 0 si ha |t+1| = t+1, il che giustifica il passaggio ln|t+1| → ln(√x+1)); verificati con SymPy 2t/(1+t) = 2 − 2/(t+1) e D[2√x − 2ln(√x+1)] = 1/(1+√x). Nessuna comparsa, nessuna figura.

## Unità 35 — Integrazione di funzioni razionali fratte
- Parole: 339 su 5 pagine di traccia (127–131; la parte superiore di pagina 127
  appartiene ancora all'unità 34, già pubblicata).
- Rettifica: nessuna. Verificati con SymPy tutti i passaggi: $\int(6x-2)/(3x^2-2x-1)dx
  =\ln|3x^2-2x-1|+C$; il caso $\Delta>0$ con $(5x-1)/((x-2)(x+1))=2/(x+1)+3/(x-2)$;
  il caso $\Delta=0$ con $(2x-3)/(x-2)^2=2/(x-2)+1/(x-2)^2$; il caso $\Delta<0$ generale
  e i tre esempi con arcotangente, incluso l'ultimo con la scomposizione $2x=(2x+4)-4$.
  Tutti i risultati derivano correttamente all'integranda di partenza; coincide con
  la traccia.
- Aggiunta: nulla di contenuto nuovo. Ho premesso all'esempio 1 la riga "Calcoliamo
  [...]" perché la traccia inizia direttamente dal passaggio con il fattore 1/2, senza
  scrivere l'integrale di partenza: è il minimo per rendere leggibile da dove si parte,
  non un esempio nuovo. Non ho incluso nessun quesito di maturità: una ricerca mirata
  non ha restituito un quesito reale, con anno e sessione, risolubile isolatamente con
  la sola scomposizione in fratti semplici (il tema compare di solito dentro problemi
  più ampi di studio di funzione). Nessun disegno: la traccia non ne contiene. Nessun
  interattivo: sono casi e esempi puntuali di una tecnica, senza un parametro naturale
  da far variare.
- Revisione (21/10/2026, regole 13/10): parole 265 → 92. Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 34), tolti il sommario (la condizione «numeratore di grado minore del denominatore» è passata nella domanda d'apertura) e i titoletti numerati dei casi 1–3; casi in elenco caso → conseguenza, ∫f'/f dx = ln|f| + C in .def; titoletti «Δ>0», «Δ=0», «Δ<0» (da h3 a h2); passaggi in .eq una sotto l'altra. Esempi da tre a due: tolto l'Esempio 1 (∫1/((2x+1)²+1) dx = ½ arctan(2x+1) + C); l'ex Esempio 3 ora parte da ∫2x/(x²+4x+5) dx con la scomposizione 2x = (2x+4) − 4. Correzioni: nessuna (tutte le primitive verificate con SymPy); ln|x²+4x+5| scritto senza valore assoluto (argomento sempre positivo). Nessuna comparsa, nessuna figura.

## Unità 36 — Teorema della media e valore medio
- Parole: 332 su 1,5 pagine di traccia (134 intera, e la parte iniziale di 135 fino a
  "valore medio della funzione f(x) in [a,b]", prima che inizi il teorema fondamentale
  del calcolo integrale, che apre l'unità 38).
- Rettifica: nessuna. Verificato con SymPy, sulla funzione usata nell'interattivo
  $f(x)=1+0{,}15x^2$ su $[0,4]$: integrale $=36/5$, valor medio $=9/5$, punto
  $z=4\sqrt3/3\approx2{,}309$, e la funzione differenza
  $\int_a^b f\,dx-f(z)(b-a)=16/5-3z^2/5$ si annulla esattamente in quel punto e cambia
  segno lì attorno, coerente con la lettura data dalla traccia (le due aree, rossa e
  blu, si compensano solo in quel punto).
- Aggiunta: nulla di contenuto nuovo. La traccia non contiene esempi numerici in queste
  pagine (solo enunciato e due disegni): l'unico interattivo rende manovrabile proprio
  il secondo disegno della traccia, quello delle due aree rossa e blu che la traccia
  stessa descrive come ottenute "facendo scorrere z nell'intervallo" — non è un esempio
  aggiunto, ma la resa dinamica di un'azione che la traccia descrive già a parole. Il
  primo disegno (il rettangolo equivalente all'area sotto la curva) resta invece
  statico, in SVG. Nessun quesito di maturità: il teorema della media, isolato, non è
  materia di quesito a sé; il suo uso più frequente è dentro il calcolo di valori medi
  in problemi di studio di funzione, argomento delle unità successive.
- Revisione (22/10/2026, regole 13/10): parole 255 → 61. Pagina mai revisionata: impaginazione a quaderno (stile e script dell'unità 35), tolti il sommario e i commenti al rettangolo e al valore medio; apertura a domanda; teorema in .def con la condizione «f continua in [a,b]» e la formula in .eq rossa; valore medio in .def rosso, introdotto da «Dividendo per b − a»; lettura con le due aree in una frase. Correzioni: la scritta del grafico interattivo riportava «area rossa − area blu = 3,2 − 0,6z²», ma quella espressione è area blu − area rossa (verificato con SymPy: area blu − area rossa = 16/5 − 3z²/5; integrale 36/5, valor medio 9/5, z = 4/√3); ora «area blu − area rossa». Nessuna comparsa. Figure rifatte da script in SVG (tolto Plotly): rettangolo equivalente calcolato su f(x) = 1 + 0,15x² in [0,4] con z = 4/√3 (prima curva tracciata a occhio); aree rossa e blu con cursore su z (0–4), «aree uguali» in verde vicino a z ≈ 2,31. Nessun esempio (la traccia non ne ha), nessuna figura decorativa.

## Unità 37 — Teorema fondamentale del calcolo integrale
- Parole: 414 su circa 1,85 pagine di traccia equivalenti (metà finale di pag. 135, da
  "Teorema fondamentale del calcolo integrale" dopo la chiusura dell'unità 37, più tutta la
  pag. 136, più la parte iniziale di pag. 137 fino ai tre esempi numerici inclusi; il resto
  di pag. 137, che apre "Calcolo delle aree", appartiene all'unità 39).
- Rettifica: nessuna. Verificati con SymPy $D(x^2+c)=2x$ e $F(b)-F(a)=b^2-a^2$; i tre esempi
  numerici $\int_1^5 2\,dx=8$, $\int_3^4 1/x\,dx=\ln4-\ln3$,
  $\int_0^1(x^2+2x+1)dx=7/3$: tutti coincidono con la traccia.
- Aggiunta: un quesito d'esame (punto 5 della struttura richiesta per la matematica di
  quinta). Scelto il quesito 7 del questionario, Esame di Stato di Liceo Scientifico,
  corso di ordinamento, sessione ordinaria 2002 (fonte: testo ufficiale della prova,
  www.matematica.it/tomasi/matls/2002/prove2002/ord2002.pdf), perché richiede solo il
  teorema appena introdotto insieme alla regola della catena (unità 15), già disponibile.
  Verificato con SymPy: per $f(x)=\int_x^{x+1}\ln t\,dt$ si ha $f'(x)=\ln(x+1)-\ln x$.
  Nessun altro contenuto nuovo: la frase sul significato della derivata di $F$ (la
  velocità di crescita dell'area uguale all'altezza della curva) spiega a parole il
  teorema appena enunciato, senza aggiungere risultati. L'unico interattivo rende
  dinamica la stessa figura della traccia (area accumulata da $a$ a $x$), con una funzione
  di prova $f(t)=0{,}15t^2+0{,}5$ non tratta dalla traccia (che non fissa una $f$
  esplicita per quel disegno), sullo stesso principio già usato nei widget delle unità 08
  e 37.
- Revisione (22/10/2026, regole 13/10): parole 303 → 116. Pagina mai revisionata: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 36), tolti sommario e la spiegazione a parole del teorema («Il significato è tutto nella derivata…»); apertura a domanda; funzione integrale, teorema fondamentale e formula di Newton-Leibniz in tre .def rosse con le ipotesi (f continua in [a,b]); costante additiva in una .eq; titoletti «Calcolo dell'integrale definito», «Esempio 1», «Esempio 2», «Quesito d'esame»; quesito d'esame tenuto, svolgimento in due passi numerati. Esempi da tre a due: tolto ∫₁⁵ 2 dx = 8. Nessuna correzione al testo (SymPy: ∫₃⁴ 1/x dx = ln4 − ln3, ∫₀¹(x²+2x+1)dx = 7/3, f′(x) = ln((x+1)/x)). Correzione alla figura: l'etichetta «a» era lontana dall'inizio dell'area (che partiva dall'origine); ora a = 1 e l'area parte da a. Plotly (caricato e non usato) tolto; figura rifatta da script con cursore su x (1–5), area tratteggiata e valori F(x) = x³/20 + x/2 − 11/20 (SymPy) e f(x) a fianco. Nessuna comparsa, nessuna figura decorativa.

## Unità 38 — Calcolo delle aree
- Parole: 598 su circa 4,85 pagine di traccia (dal punto medio di pag. 137, dove inizia
  "Calcolo delle aree" dopo la chiusura dell'unità 38, fino a fine pag. 141; pag. 142 apre
  "Calcolo di Volumi", unità 40).
- Rettifica: nessuna. Verificati con SymPy tutti i calcoli: $\int_0^{2\pi}\sin x\,dx=0$ e,
  spezzato, $\int_0^\pi\sin x\,dx-\int_\pi^{2\pi}\sin x\,dx=4$; l'esempio $x^3$ su $[-1,1]$
  con area $1/2$; l'esempio $y=\sqrt{2x}$ con $A=\int_2^4 y^2/2\,dy=28/3$. Tutti coincidono
  con la traccia.
- Aggiunta: nessun contenuto nuovo di sostanza. Ho premesso alla sezione "Area compresa tra
  due curve" due frasi in italiano corrente prima della definizione formale (idea prima della
  formalizzazione, come richiesto), e due frasi di collegamento minime (dopo l'esempio del
  seno, e prima dell'esempio di x^3) per rendere esplicito un passaggio che nella traccia è
  solo implicito nel disegno. Nessun quesito di maturità: ho cercato negli archivi delle
  prove d'esame (matefilia, eurekamat, matematika.it) un quesito isolato del questionario
  sul calcolo di un'area, risolubile senza dover riprodurre un problema intero con una f(x)
  definita altrove; tutti i quesiti trovati sull'argomento sono punti interni a un problema
  (dipendono da una funzione studiata nei punti precedenti dello stesso problema), quindi non
  citabili isolatamente con onestà. L'unico strumento interattivo (traslazione verticale di
  due curve di una quantità h, con l'area verde invariata) rende dinamica esattamente la
  coppia di disegni della traccia a pag. 139-140 che mostra le curve prima e dopo la
  traslazione; usa due funzioni di prova non tratte dalla traccia (che lì non fissa una
  coppia esplicita), sullo stesso principio già impiegato nei widget delle unità 08, 37 e 38.
- Revisione (23/10/2026, regole 13/10): parole 590 → 156. Pagina mai revisionata: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 37), tolti sommario, le frasi introduttive («Immaginiamo due curve…», «Quando conviene…») e i commenti finali («L'area vera…», «Il principio è sempre lo stesso…»); apertura a domanda; i tre casi f ≥ 0, f ≤ 0, f che cambia segno in elenco caso → conseguenza; titoletti «Esempio 1», «Area fra due curve», «Area rispetto all'asse y», «Esempio 2»; area fra due curve e area rispetto all'asse y in due .def rosse con le ipotesi (f ≥ g in [a,b]); traslazione di h, curve che si intersecano in c e tratto negativo rispetto all'asse y in .eq con le condizioni. Esempi da tre a due: tolto l'esempio di x³ su [−1,1] (A = 1/2) con il suo pannello di figura. Nessuna correzione al testo (SymPy: ∫₀^{2π} sin x dx = 0, A = 4, ∫₂⁴ y²/2 dy = 28/3, area del widget 16/3). Nessuna comparsa. Figure rifatte da script con curve calcolate (prima tracciate a occhio con curve di Bézier): seno con tratto positivo e negativo; regione fra f e g; traslazione con cursore su h (area 16/3 a fianco); curve che si intersecano con c calcolato per bisezione; due pannelli rispetto all'asse y (corretto il secondo: ora la curva è positiva in [a,c] e negativa in [c,b], come nella formula); y = √(2x) con la regione per 2 ≤ y ≤ 4 (ora coerente con x = y²/2, prima disegnata a occhio). Nessuna figura decorativa.


## Unità 39 — Volumi dei solidi di rotazione
- Parole: 439 su 3 pagine di traccia (pag. 142-144, fino alla fine dell'esempio 3; il resto
  di pag. 144, "Integrali impropri", appartiene all'unità 41 e non è stato toccato).
- Rettifica: nessuna. Verificati con SymPy tutti e tre gli esempi: $\pi\int_{-1}^1e^{2x}dx=
  \pi(e^2-e^{-2})/2$; $\pi\int_1^4 y\,dy=15\pi/2$; con i gusci cilindrici,
  $2\pi\int_0^2(x^2-x^3/2)dx=4\pi/3$. Tutti coincidono esattamente con la traccia.
- Aggiunta: nessun contenuto nuovo di sostanza rispetto alla traccia. Ho cercato online
  (matepratica.it) un quesito isolato e autosufficiente sul volume di un solido di
  rotazione, trovando il quesito 2 della sessione ordinaria 2015 (dimostrazione della
  formula del tronco di cono come solido di rotazione), risolubile con la sola formula
  $V=\pi\int_a^b[f(x)]^2dx$ appena introdotta; verificato con SymPy che l'integrale dà
  esattamente $\frac13\pi h(R^2+r^2+Rr)$. L'unico strumento interattivo mostra, con un
  cursore su $x_0$, il raggio $f(x_0)=e^{x_0}$ e il volume accumulato dell'esempio 1: usa
  gli stessi dati numerici dell'esempio, senza introdurre una funzione nuova.
- Revisione (24/10/2026, regole 13/10): parole 378 → 149 (sommario incluso). Pagina mai revisionata: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 38), tolti sommario e frasi introduttive; titoletti tenuti per i tre metodi (asse x, asse y, gusci), «Esempi» diviso in «Esempio 1» ed «Esempio 2» con Dati/Calcolare; le tre formule in .def rosse, gusci in due voci caso → conseguenza. Esempi da tre a due: tolto l'esempio 2 (y = x², rotazione attorno all'asse y, V = 15π/2) e il quesito d'esame 2015 sul tronco di cono (nota). Correzioni: il guscio era descritto con la «superficie laterale 2πx f(x)» sommata a dare il volume → volume del guscio 2πx f(x) dx; aggiunte le ipotesi f ≥ 0 e 0 ≤ a < b per il metodo dei gusci; nella figura dei gusci il guscio era etichettato «a» e «b» come l'intervallo → ora raggio x e altezza f(x). Verificati con SymPy π(e² − e⁻²)/2 ≈ 11,39 e 4π/3. Nessuna comparsa. Figure rifatte da script: regione e solido con sezione per l'asse x; solido con sezione per l'asse y; gusci sulla funzione dell'Esempio 2; strumento interattivo dell'Esempio 1 ridotto a figura con cursore su x₀ (raggio, sezione, πr², V da −1 a x₀).

## Unità 40 — Integrali impropri
- Parole: 159 su circa 0,55 pagine di traccia (la parte finale di pag. 144, dalla
  scritta "Integrali impropri" fino in fondo alla pagina, che è anche l'ultima del PDF;
  la parte iniziale della stessa pagina, esempio 3 dei volumi di rotazione, appartiene
  all'unità 40 e non è stata toccata).
- Rettifica: nessuna. Verificato con SymPy: la primitiva di $x^{-2/3}$ è $3\sqrt[3]{x}$
  (branca reale), $F(z)=3\sqrt[3]{z}+3\sqrt[3]{2}$ con $F(-2)=0$, e
  $\lim_{z\to0^-}F(z)=3\sqrt[3]{2}\approx3,78$.
- Aggiunta: il solo passaggio finale del limite $z\to0^-$, che la traccia imposta
  (l'ultima riga scritta è proprio $F(z)=3\sqrt[3]{z}+3\sqrt[3]{2}$, ultima riga della
  pagina 144, ultima pagina del PDF) ma non chiude con un valore numerico: ho completato
  il calcolo già impostato, senza introdurre un metodo nuovo. Nessun esempio aggiunto:
  l'unico esempio è quello della traccia. Nessun quesito di maturità: l'argomento, isolato
  e su mezza pagina, non è materia di quesito a sé nel percorso della quinta; la traccia
  stessa non sviluppa il caso di intervallo illimitato, quindi la pagina resta limitata al
  solo caso con asintoto verticale che compare nella traccia.
- Revisione (24/10/2026, regole 13/10): parole 114 → 53 (sommario incluso). Pagina mai revisionata: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 39), tolti sommario e il titoletto «Asintoto verticale in un estremo» (tenuto «Esempio»); apertura a domanda, ipotesi (asintoto in x = b, f integrabile su ogni [a,z] con z < b) in una frase, definizione in .def rosso, esito del limite in elenco caso → conseguenza (la condizione «se il limite è finito» era nella didascalia; aggiunta la voce «limite infinito → non converge»), esempio Dati/Calcolare con F(z) e limite in due .eq. Nessuna correzione (SymPy: F(z) = 3∛z + 3∛2, limite 3∛2 ≈ 3,78). Nessuna comparsa. Figure rifatte da script: grafico generico calcolato (f = 0,6/√(b − x)) con asintoto rosso tratteggiato e area da a a z; grafico dell'esempio calcolato su entrambi i lati dell'asintoto, cursore su z con punto mobile, area e F(z) a fianco («→ 3,78» in verde vicino a 0). Nessun esempio tolto, nessuna figura decorativa.

## Unità 41 — Introduzione e problema di Cauchy
- Parole: 470, unità ex novo (nessuna pagina di traccia: argomento assente dagli
  appunti manoscritti, come indicato dal campo "nuovo" dell'area Equazioni
  differenziali).
- Rettifica: nessuna, non essendoci una traccia da cui partire.
- Aggiunta: l'intera unità è redatta ex novo per costruzione, come da istruzioni
  per quest'area. Contenuto limitato al minimo indispensabile per introdurre il
  linguaggio (equazione differenziale, ordine, integrale generale e particolare,
  problema di Cauchy), con un solo esempio (y'=2x, con condizione y(0)=3), verificato
  con SymPy: la derivata di $x^2+C$ è $2x$, e imponendo $y(0)=3$ si ottiene $C=3$.
  Nessun quesito di maturità: l'unità è puramente introduttiva e non sviluppa ancora
  alcuna tecnica risolutiva, in linea con la regola per cui nelle unità iniziali di un
  argomento è normale che non ci sia nessun quesito; i quesiti reali su equazioni
  differenziali richiedono le tecniche delle unità 43-45. L'unico strumento
  interattivo mostra il fascio di parabole $y=x^2+C$ al variare di $C$ e il punto fisso
  $(0,3)$, per rendere visibile che la condizione iniziale seleziona un solo membro
  della famiglia.
- Revisione (24/10/2026, regole 13/10): parole 401 → 107 (sommario incluso). Pagina mai revisionata: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 40), tolti sommario, i tre titoletti («Che cos'è un'equazione differenziale», «Integrale generale e integrale particolare», «Il problema di Cauchy»), l'introduzione e il rimando all'unità sulle equazioni a coefficienti costanti; apertura a domanda; definizione in .def rosso, esempi di ordine e integrale generale/particolare in elenco caso → conseguenza; problema di Cauchy in .def rosso con sistema; esempio Dati/Calcolare in una .eq (verificato con SymPy: C = 3). Correzioni: le n condizioni iniziali precisate (valori di y, y′, …, y⁽ⁿ⁻¹⁾ in x₀); unicità della soluzione «sotto opportune ipotesi sull'equazione» (prima affermata senza condizioni). Nessuna comparsa. Figura rifatta da script con l'aiuto Piano: famiglia y = x² + C calcolata, cursore su C (ora 1–5, prima −3–5, per non sovrapporre le curve alle etichette) con «passa per (0, 3)» in verde per C = 3; tolte le etichette P(0, 3) e i valori sull'asse y per evitare sovrapposizioni. Nessun esempio tolto, nessuna figura decorativa.

## Unità 42 — Primo ordine: y' = f(x) e variabili separabili
- Parole: 353, unità ex novo (nessuna pagina di traccia: argomento assente dagli
  appunti manoscritti, come per tutta l'area Equazioni differenziali).
- Rettifica: nessuna, non essendoci una traccia da cui partire.
- Aggiunta: l'intera unità è redatta ex novo per costruzione, come da istruzioni per
  quest'area. Due soli casi trattati, quelli del titolo dell'unità: y'=f(x) (con un
  solo esempio, y'=3x²-2, la cui primitiva x³-2x è stata verificata con SymPy) ed
  equazioni a variabili separabili (definizione, metodo, nota sulla soluzione
  costante da g(y)=0, e un solo esempio completo, y'=2xy, risolto come integrale
  generale y=Ce^(x²) e poi come problema di Cauchy con y(0)=1, da cui C=1; verificato
  con SymPy che d/dx(Ce^(x²)) = 2x·Ce^(x²) e che imponendo y(0)=1 si ottiene C=1).
  Non ho usato l'esempio classico della crescita esponenziale P'=kP per non
  anticipare i modelli di decadimento e crescita logistica, assegnati esplicitamente
  all'unità 45 dal campo "descrizione" dell'area. Nessun quesito di maturità: ho
  cercato online (matefilia, matematicaoltre, matematicaescuola) un quesito isolato
  su un'equazione a variabili separabili risolvibile senza il fattore integrante
  dell'unità 44 né i modelli dell'unità 45; le fonti trovate mostrano solo materiale
  didattico generico o quesiti che fanno parte di un problema più ampio, non citabili
  isolatamente con onestà, quindi la sezione dei quesiti resta assente in questa
  unità, come già accaduto per le unità 39 e 41. L'unico strumento interattivo mostra
  il fascio di curve y=Ce^(x²) al variare di C, incluso il caso singolare C=0, e il
  punto fisso (0,1) che seleziona la soluzione del problema di Cauchy.
- Revisione (25/10/2026, regole 13/10): parole 298 → 94 (sommario escluso). Pagina mai revisionata: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 41), tolti sommario e frasi di introduzione e commento; titoletti ridotti a «Caso y' = f(x)», «Variabili separabili», «Esempio»; apertura a domanda; integrale generale di y' = f(x) e forma y' = f(x)g(y) in .def rossi; separazione e integrazione in una .eq; soluzione costante da g(y₀) = 0 in .nota di una frase; esempio y' = 2xy, y(0) = 1 in formato Dati/Calcolare con due .eq (verificato con SymPy: y = Ce^(x²), C = 1). Tolta la nota «la costante va determinata dopo l'integrale generale» (ripete il procedimento mostrato dall'esempio). Precisato «F primitiva di f su un intervallo». Nessuna correzione concettuale. Nessuna comparsa. Figura rifatta da script con l'aiuto Piano dentro .fig: famiglia y = Ce^(x²) calcolata, cursore su C (−2…2) con «passa per (0, 1)» in verde per C = 1 e «soluzione costante y = 0» per C = 0; tolte l'etichetta P(0, 1) e la legenda testuale. Nessun esempio tolto, nessuna figura decorativa.

## Unità 43 — Equazioni lineari del primo ordine
- Parole: 287, unità ex novo (nessuna pagina di traccia: argomento assente dagli
  appunti manoscritti, come per tutta l'area Equazioni differenziali).
- Rettifica: nessuna, non essendoci una traccia da cui partire.
- Aggiunta: l'intera unità è redatta ex novo per costruzione, come da istruzioni per
  quest'area. Due soli casi trattati, quelli del titolo: l'omogenea y'+a(x)y=0
  (risolta per separazione, con un solo esempio, y'+3y=0, y=Ce^(-3x)) e la completa
  con il fattore integrante mu(x)=e^(int a(x)dx) (con un solo esempio, y'+2y=4x,
  risolto per parti fino a y=2x-1+Ce^(-2x)). Verificato con SymPy: dsolve conferma
  y=C1*exp(-3x) per l'omogenea e y=C1*exp(-2x)+2x-1 per la completa; l'integrale
  int(4x e^(2x) dx)=(2x-1)e^(2x)+C e la sostituzione della soluzione nell'equazione
  danno resto zero. Non ho usato esempi con modelli di decadimento, crescita o moto
  armonico, per non anticipare l'unità 45 a cui il campo "descrizione" dell'area li
  assegna esplicitamente. Nessun quesito di maturità: l'argomento richiede tecniche
  proprie di quest'area e non compare isolato nei quesiti reali senza sconfinare nei
  modelli dell'unità successiva, come già per le unità 42 e 43. L'unico strumento
  interattivo mostra il fascio di curve y=2x-1+Ce^(-2x) al variare di C, con
  l'asintoto obliquo comune y=2x-1 verso cui tutte le curve convergono quando x
  cresce, per rendere visibile perché l'integrale generale della completa è la somma
  di una soluzione particolare e dell'integrale generale dell'omogenea.
- Revisione (25/10/2026, regole 13/10): parole 219 → 80 (sommario incluso prima, didascalie e formule escluse). Pagina mai revisionata, riscritta: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 42); apertura a domanda con l'ipotesi «a e b continue su un intervallo»; casi b = 0 / b ≠ 0 in elenco caso → conseguenza; tolti sommario, titoletti «Il caso omogeneo» e «Il caso completo: il fattore integrante» (ridotti a «Caso omogeneo», «Caso completo», «Esempio») e i paragrafi di spiegazione; separazione in una .eq, integrale generale dell'omogenea e formula risolutiva della completa in .def rossi; fattore integrante con μ' = aμ in una frase e una .eq; esempio y' + 2y = 4x in formato Dati/Calcolare con due .eq; nota ridotta a una frase (particolare + omogenea). Controllo concettuale (SymPy): dsolve conferma y = Ce^(−3x) e y = 2x − 1 + Ce^(−2x), ∫4x e^(2x) dx = (2x − 1)e^(2x) + C; nessuna correzione. Nessuna comparsa. Figura rifatta da script con l'aiuto Piano: famiglia calcolata, retta y = 2x − 1 rossa tratteggiata, cursore su C (−2…2) con «soluzione particolare» in verde per C = 0; tolte la legenda testuale sotto il grafico e l'etichetta interna della retta (indicata in didascalia). Nessun esempio tolto, nessuna figura decorativa.

## Unità 44 — Secondo ordine a coefficienti costanti e modelli applicativi
- Parole: 463, unità ex novo (nessuna pagina di traccia: argomento assente dagli
  appunti manoscritti, come per tutta l'area Equazioni differenziali; è anche
  l'ultima unità del percorso di matematica quinta).
- Rettifica: nessuna, non essendoci una traccia da cui partire.
- Aggiunta: l'intera unità è redatta ex novo per costruzione, come da istruzioni per
  quest'area. Contenuto limitato a ciò che il campo "descrizione" dell'unità elenca:
  l'equazione caratteristica nei tre casi del discriminante (con un solo esempio per
  caso: y''-3y'+2y=0, y''-4y'+4y=0, y''+4y=0) e le tre applicazioni indicate,
  decadimento, moto armonico e crescita logistica, ciascuna richiamata con la sola
  formula risolutiva, senza derivazioni nuove oltre a quelle già disponibili
  dall'unità 43 (variabili separabili). Verificato con SymPy: dsolve conferma le tre
  famiglie di soluzioni per i tre esempi (y=C1*exp(x)+C2*exp(2x);
  y=(C1+C2*x)*exp(2*x); y=C1*cos(2x)+C2*sin(2x)), la sostituzione diretta delle tre
  soluzioni nelle rispettive equazioni dà resto zero, il tempo di dimezzamento
  ln(2)/k è verificato risolvendo exp(-k*tau)=1/2, la soluzione logistica
  K/(1+A*exp(-k*t)) soddisfa y'=k*y*(1-y/K) con residuo simmetricamente nullo, e la
  soluzione del problema di Cauchy sul moto armonico (C1=1, C2=0) è confermata
  risolvendo il sistema lineare sulle condizioni iniziali. Ho incluso un quesito di
  maturità: il quesito 10 dell'Esame di Stato 2018 (fonte:
  online.scuola.zanichelli.it, testo e svolgimento ufficiale), che chiede per quali
  k la funzione 2e^(kx+2) risolve y''-2y'-3y=0 — risolubile con il solo bagaglio di
  questa unità (sostituzione diretta e fattorizzazione, senza bisogno esplicito del
  linguaggio dell'equazione caratteristica, anche se il quesito lo ricalca). Ho
  verificato con SymPy che k^2-2k-3=0 ha radici k=3 e k=-1 e che 2e^(kx+2) con questi
  due valori annulla identicamente y''-2y'-3y. L'unico strumento interattivo mostra,
  a coefficienti a=1 e c=1 fissi, la soluzione numerica (Runge-Kutta 4) di
  y''+by'+y=0 con y(0)=1, y'(0)=0 al variare di b: rende visibile la transizione fra
  l'oscillazione pura del moto armonico (b=0), l'oscillazione smorzata, il caso
  critico e il decadimento monotono (b grande), collegando in un solo disegno la
  teoria dei tre casi del discriminante appena introdotta e i modelli applicativi
  della pagina, senza introdurre l'oscillatore smorzato come argomento nuovo a sé.
  Poiché è l'ultima unità del percorso, la sezione finale non rimanda a unità
  successive ma segnala la chiusura del programma di analisi di quinta.
- Revisione (25/10/2026, regole 13/10): parole 434 → 77 (sommario incluso prima; formule e didascalie escluse). Pagina mai revisionata, riscritta: impaginazione a quaderno (stile, aiuto Piano e script dell'unità 43); apertura a domanda con le ipotesi (a, b, c reali, a ≠ 0); equazione caratteristica e Δ in una .eq; i tre casi in .def con elenco caso → conseguenza; modelli (decadimento con τ = ln2/k, moto armonico con il problema di Cauchy, logistica) ciascuno in una frase di raccordo e .eq; titoletti ridotti a «Modelli», «Esempio 1», «Esempio 2»; tolti sommario, «Fine del percorso», la nota di commento sui tre modelli e i paragrafi di spiegazione. Esempi: tenuti y'' − 4y' + 4y = 0 (Esempio 1) e il quesito 10 dell'Esame di Stato 2018 (Esempio 2, quesito/passaggi/risultato); tolti gli esempi y'' − 3y' + 2y = 0 e y'' + 4y = 0 (il caso Δ < 0 resta nel moto armonico). Correzione: precisate per la logistica le condizioni k, K > 0 e y(0) > 0 (senza, y → K non è garantito). Controllo (SymPy): dsolve conferma (C1 + C2x)e^(2x), cos ωt per il problema di Cauchy, k = 3 e k = −1, τ = ln2/k, la soluzione logistica annulla il residuo. Nessuna comparsa. Figura rifatta da script con l'aiuto Piano: soluzione di y'' + by' + y = 0, y(0) = 1, y'(0) = 0 in forma chiusa nei tre casi (prima Runge-Kutta, con testo di legenda lungo), curva b = 0 rossa tratteggiata di confronto, cursore su b (0–5) con «Δ = 0: radice doppia» in verde per b = 2. Pagina sotto le 100 parole indicative: contenuto completo. Nessuna figura decorativa.
