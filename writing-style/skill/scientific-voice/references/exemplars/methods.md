# Exemplars: methods

Real paragraphs by the author (K. Willems, PhD thesis, KU Leuven, 2020, arXiv:2103.05043, CC BY 4.0). Spelling is converted to UK/Oxford and the
author's known errors are corrected. Placeholders: [CIT] = citation, [REF] = reference to a figure, section or
equation, [QTY] = quantity with unit, [MATH] = inline symbol, [EQ] = display equation.

Imitate how the paragraphs are built, their rhythm and connectives, not their content.

## Methods 1

> All concentration-dependent parameters use the local ionic strength rather than their individual ion concentrations. Though valid for electroneutral bulk solutions, this approximation no longer holds inside the electrical double layer (i.e., near charged surfaces or inside small nanopores), where local electroneutrality is violated. The main reasons for making this simplification regardless are the lack of non-bulk experimental data and the absence of a tractable analytical model. Furthermore, we will see in [REF] that the current implementation of our concentration-dependent functions will lead to an excellent agreement with the experimental data in all but the most extreme cases, justifying our choice a posteriori.

**Why it is typical:** States an approximation, says where it breaks down, why it is used anyway, and that it is justified 'a posteriori'. Frank about limitations.

## Methods 2

> Next to the protein chains, the crystal structure of FraC (PDBID:4TSY [CIT]) also contains several fragments of the lipid SPH that form a structural part of the pore itself ([REF]). Given that their charged headgroups are positioned outside of the lumen of the pore, we do not expect these lipids to contribute significantly to its electrostatics. Therefore, we opted not to include these in our homology models and simulations.

**Why it is typical:** Short reasoning about a modelling choice: 'Given that …, we do not expect … Therefore, we opted not to …'.

## Methods 3

> To calculate the correct equilibrium electrostatic potentials of biological nanopores at lower pH values, we extended the Python code of PDB2PQR (‘fractional-PDB2PQR’) with the ability to assign partial protonation states. The adapted program uses as input (1) a fully protonated PQR molecule (obtained by running PDB2PQR at pH 1), (2) the per-residue [MATH] values (calculated by either PROPKA [CIT] or DelPhiPKa [CIT]), (3) a user-defined pH value and (4) the force-field of choice. This approach was used to compute the electrostatics of the FraC variants at pH 4.5 and 7.5 [CIT].

**Why it is typical:** Describes software: what was extended, the inputs listed as (1)–(4) inside one sentence, and where it was applied.

## Methods 4

> The dwell times of the DHFR protein blocks were extracted from single-nanopore channel recordings using the ‘single-channel search’ algorithm of the pCLAMP 10.5 (Molecular Devices, San Jose, USA) software suite. The process was monitored manually, and any events shorter than [QTY] were discarded. We processed the dwell time data, and fitted the double barrier model to it, using a custom Python code employing the NumPy [CIT], pandas [CIT], and lmfit [CIT] packages. Fitting of the exponential models to the data was performed using non-linear least-squares minimization with the Levenberg-Marquardt algorithm as implemented by lmfit. Note that to improve the robustness and quality of the fitted parameters, we moved the exponential prefactors into the exponential and we fitted the natural logarithm of the equations to the natural logarithm of the dwell time data.

**Why it is typical:** Data analysis: passive for routine steps, active 'we' for the author's choices, exact software and algorithm names, and a 'Note that …' sentence explaining a technical trick.
