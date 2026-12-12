# Thesis review: things I did not change

The copy edit changed language only. While reading, the editors found these possible content slips,
which you should judge yourself. Line numbers refer to the edited files.

## Likely factual or notation errors

| Where | Concern |
|---|---|
| `nanopores.tex:741` | Likely should be \tb-tongue. The monomer panel (L733-736) and the pore-formation text (L806-807) both call this motif the hydrophobic beta-tongue / beta-hairpin that swings out and inserts into the bilayer; no alpha-tongue is defined anywhere in the chapter. Not edited as instructed. |
| `nanopores.tex:736` | The pore-formation text at L808 names Phe190 as the stabilizing aromatic residue removed from the hydrophobic pocket. One of the two residue numbers is wrong. |
| `nanopores.tex:2408` | The mapping appears reversed: constant total energy is the microcanonical (NVE) ensemble and constant temperature the canonical (NVT) one. I only moved 'respectively' to the end of the clause (word order) and left the pairing untouched. |
| `electrostatics.tex:843` | Both sides say positive bias; cis capture is likely at negative bias (L841 says trans = positive). |
| `electrostatics.tex:914` | E261R is not in the PlyAB-R mutation list at L837-838 (E260R, E270R only). |
| `electrostatics.tex:1161` | D10R replaces aspartate (D), not glutamate. |
| `electrostatics.tex:1272` | Second panel should probably be 'right' (L1347-1349 cite left/right for 150/85). |
| `electrostatics.tex:1331` | ReFraC barrier given as 14 kT everywhere else (L1266, L1318, L1342, L1399). |
| `electrostatics.tex:1623` | z=200 Å is the cis entry; caption (L1670) gives 65 Å for this panel. |
| `electrostatics.tex:1663` | A drop from 40 to 60 is a rise; range probably reversed (60 to 40). |
| `electrostatics.tex:1849` | Second case should be phi, not r (math, not edited). |
| `electrostatics.tex:1897` | Boltzmann factor lacks a minus sign in the exponent. |
| `electrostatics.tex:1939` | Lowering goes from 7.5 to 4.5; range reversed. |
| `trapping.tex:290` | A turnover number has units of per second, not seconds; the unit is probably \per\second (or the quantity is a turnover time). |
| `trapping.tex:698` | \DHFR{5}{O2} is first excluded as unsuitable and then listed among the suitable 'other' variants. One of the two is likely a wrong variant label (perhaps \DHFR{4}{O2}). |
| `trapping.tex:413` | The figure caption (L364) and the methods (L1326) give the body beads as \SI{-1.43}{\ec} with \SI{1.6}{\nm} diameter; here the charge is -1.7143 e. Charges and radius/diameter conventions disagree. |
| `trapping.tex:1431` | Ratio of a quantity with itself is 1, so the log term vanishes; the numerator was probably meant to be \dxcis (cf. the simple model at L1417). |
| `trapping.tex:1180` | The unit macro \Vt differs from \kbt\per\ec used for the same quantity in the same sentence; possibly the wrong unit macro. |
| `trapping_appendix.tex:47` | Exponent appears wrong: should likely be e^{-\rate t}; \kbt is k_B T, not kt. Later equations use e^{-kt}. |
| `trapping_appendix.tex:1395` | Second definition should almost certainly be \rate_{\rm{on}}; \rate_{\rm{off}} is defined on the same line as 1/\tau_{off}. |
| `epnpns.tex:707` | Residuals cross-referenced to the equation, not fig:epnpns_concentration_solv_eta. |
| `epnpns.tex:780` | Residuals cross-referenced to the equation, not fig:epnpns_concentration_solv_rho. |
| `epnpns.tex:643` | Text puts fitting residuals in the left panel(s); every figure caption says residuals are on the right. |
| `epnpns.tex:709` | Below eta0 = 8.904e-4 Pa s although viscosity rises with concentration; likely 1.75e-3. |
| `epnpns.tex:467` | Na/Cl mobilities are ~5.19e-8 and 7.91e-8 m^2/(V s) (cf. table note b); e-4 matches cm^2 units. |
| `epnpns.tex:835` | Sign differs from table (L463, L471: d+P2); X(0)=0.06 at L854 matches d+P2. L843 'negative beyond the offset' then also unclear. |
| `transport.tex:281` | 50 frames from the final 5 ns means one every 100 ps, not 100 fs. |
| `transport.tex:958` | Order is reversed: PS/PB regions paired with PB/PS quantities by 'respectively'. |
| `transport.tex:1043` | Lower bound should be -1.85 (minus sign missing), as elsewhere. |
| `transport.tex:1208` | Paragraph is about negative voltages, and Na is lower in the lumen at negative bias (L883); 'positive' looks wrong. |
| `transport.tex:1614` | Ni-NTA uses Ni2+; \ce{Ni+} is likely a typo for \ce{Ni^2+}. |

## Queries (wording or markup worth a second look)

| Where | Concern |
|---|---|
| `nanopores.tex:660` | Residue naming inconsistent with the rest of the sentence and chapter (Asp13--Gly15, Tyr118): D45 is presumably Asp45. Left as is because it touches a residue identifier. |
| `nanopores.tex:733` | The body text (L792-793) describes the ClyA monomer core as a bundle of four long helices (\ta A, \ta B, \ta C, \ta F), i.e. five vs four helices and \ta A vs \ta A1/\ta A2. Possibly both correct at different levels of detail; not edited. |
| `nanopores.tex:1824` | 'identity tensor vector' looks like one word too many (identity tensor), but it may mirror the macro's intended meaning; left untouched. |
| `nanopores.tex:2514` | Strict subject-verb agreement would give 'is'; with the following three-item list 'are' is defensible, so left as written. |
| `nanopores.tex:2639` | Trailing comma inside the citation key list; likely a stray comma that may produce an empty bibliography key. Not edited (bibliography keys are out of scope). |
| `nanopores.tex:157` | 'achieving ... difficult to achieve' repeats the verb within one sentence; grammatical, so left alone rather than rewording. |
| `electrostatics.tex:242` | Noun missing after 'water-soluble and pore' (forms/states?); left as is. |
| `electrostatics.tex:1661` | Stray 'up' (or missing word); unclear intent, left unchanged. |
| `electrostatics.tex:151` | Three pores listed, then 'These two pores'; check intended referents. |
| `trapping.tex:427` | The cited figure is labelled as the \DHFR{4}{S} bead model; \DHFRt{} may be the wrong construct name here (also at L1278, L1281, L1325). |
| `trapping.tex:937` | 'about' duplicates the \approx inside the quantity; one of the two is redundant (not edited because it touches a number). |
| `trapping.tex:934` | 'APBS' written in plain text here while \gls{apbs} is used everywhere else; left unchanged because it would add a glossary command. |
| `trapping.tex:245` | Singular 'cylinder' with 'each other' reads oddly; could be 'cylinders stacked on top of one another'. Left as is to avoid a taste change. |
| `trapping_appendix.tex:87` | Plain k used here and in L117-126 where \rate is the macro elsewhere; notation inconsistency in math. |
| `trapping_appendix.tex:27` | 'kinematic' may be intended as 'kinetic'; the section is about kinetics (rates), not kinematics. |
| `trapping_appendix.tex:534` | 'force due to the ... force' is redundant; L517 says 'force due to the electro-osmotic flow'. Likely 'flow' intended, but not edited since it touches the physical definition. |
| `trapping_appendix.tex:248` | Sentence is hard to parse; a word may be missing ('is defined as appearing ... in order to keep'). Not edited because the intended meaning is unclear. |
| `trapping_appendix.tex:1030` | Possible wrong equation reference: the surrounding text and the complex-parameter table point to eq:double_barrier_complex. |
| `trapping_appendix.tex:1162` | Stray space between \SI arguments will typeset oddly; markup issue, left untouched. |
| `trapping_appendix.tex:1211` | List punctuation is irregular (no conjunction/Oxford comma pattern); left as is since the grouping of mutants is content. |
| `trapping_appendix.tex:1394` | 'conventional distributions' may be a slip (conditional? conventional histograms?); meaning unclear, so not edited. |
| `epnpns.tex:806` | Missing backslash: should be \percent (LaTeX unit macro, not edited). |
| `epnpns.tex:675` | Given as 96485.33 at L260; harmonize the value. |
| `epnpns.tex:665` | 'between' + \SIrange renders 'between 0 to 5 M'; use 'from ... to' or 'between ... and'. |
| `epnpns_appendix.tex:29` | Check that ch:trapping (not ch:transport) is the intended chapter that uses these weak forms. |
| `transport.tex:392` | The same symbol (\stdev) has two values for the density and charge Gaussians; L418 also writes \sigma literally. Check this is intended. |
| `transport.tex:771` | The arithmetic mean of 0.57 and 0.84 is 0.705 (P: 3.35), not 0.66 (1.9). 'Average' may need qualifying. |
| `transport.tex:1382` | Elsewhere the surface quantity is written $\pav{\Qion}{\text{PS}}$. |
| `transport.tex:868` | 0.05 to 0.31 is a ~6-fold change, less than an order of magnitude. |
| `transport_appendix.tex:167` | Stray ')' in table header; LaTeX markup, not edited. |
| `conclusion.tex:338` | 'simulant' means an imitation; the author also jokes 'my fellow simulant' in the preface, so likely deliberate. 'modeler'? |
| `conclusion.tex:185` | 'It' follows a plural subject; 'They are' or 'This is' would agree. |
| `conclusion.tex:225` | Unhyphenated compound modifier, but used unhyphenated thesis-wide (about 20 times); left for consistency. |
| `conclusion.tex:304` | Unbalanced 'not only ... but'; left because the fix needs restructuring. |
| `preface.tex:67` | Dutch typo: 'met' should probably be 'me'. Not edited (Dutch). |
| `preface.tex:82` | Dutch: stray 'mijn' (or should read 'mijn vrienden'). Not edited (Dutch). |
