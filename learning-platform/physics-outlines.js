// Editorial outlines retained on the section Overview pages until narrative replaces them.
const physicsOutlines = {
  vacuum: {
    premise: 'What the vacuum must satisfy → which geometry survives those requirements → what structural cost that geometry predicts.',
    pages: [
      ['vacuum-baseline', 'What changes when there is no outside system to supply information or resources?', 'Quiescent Equilibrium, zero external flux, and the Closure Constraint. Establish the scope of the static baseline.'],
      ['vacuum-finiteness', 'What structure can have bounded information requirements?', 'The argument for discreteness, homogeneity, and a lattice. Connect to Capacity and Margin.'],
      ['vacuum-conservation', 'What must survive encoding, decoding, and changes of description?', 'Positive definiteness, periodic closure on a torus, evenness, self-duality, and unimodularity. Use illustrations and a substantial Formal treatment.'],
      ['vacuum-causality', 'How can a finite system distinguish successive states without an external clock?', 'Serialization, causal aliasing, and the requirement Δ ≥ N. Animate two states competing for one temporal slot.'],
      ['vacuum-e8', 'How does the paper narrow the candidate geometries to one?', 'Dimensions divisible by eight, uniqueness at eight dimensions, and the additional specification needed to choose among alternatives.'],
      ['vacuum-sectors', 'How does the substrate distinguish an address from the state at that address?', 'D₄ ⊕ D₄, the glue reconstructing E₈, coordinate and internal sectors, triality, and the proposed 16-channel structure per sector.'],
      ['vacuum-spacetime', 'How does a Euclidean substrate lead to observable spacetime?', 'Coordinate sector, Clifford-algebra argument for Lorentzian signature, substrate versus projection. Appendix A and mirror states belong in Formal.'],
      ['vacuum-boundary', 'What distinguishes a persistent entity from its surroundings?', 'Localized topological defects, the proposed spherical boundary with χ = 2, and configuration count σ = 3 + 2 = 5. Distinguish the entity boundary from the substrate’s periodic topology.'],
      ['vacuum-cycle', 'How is the fundamental cycle constrained?', 'Total node capacity N = 32, class-number-one candidates, and 32 ≤ Δ ≤ 64. Appendix B belongs in Formal.'],
      ['vacuum-resolution', 'How much description resolves an entity and its next state?', 'Manifold resolution 172, intrinsic load 23, embedding load 31, and substrate load 188. Show dependencies on earlier results.'],
      ['vacuum-pillars', 'What does each pillar contribute to geometric impedance?', 'Six impedance terms, positive structural costs, and negative coordination contributions.'],
      ['vacuum-impedance-theorem', 'Why do the six contributions add?', 'The Additive Impedance Theorem and its argument for unit coefficients and no cross-terms.'],
      ['vacuum-prediction', 'What does the calculation predict, and how could it be tested?', 'Zgeo ≈ 137.035999212, its proposed correspondence with inverse fine-structure coupling, measurement comparisons, Quantization Gap, and falsification criterion.'],
    ],
    notes: [
      'Use a derivation map near the beginning and highlight the current step on each page.',
      'Formal distinguishes the mathematical result, the physical requirement, and the argument connecting them. Map claims to Lean declarations and their axioms when the project becomes available.',
      'Finish this section at the geometric index and its first empirical test. Develop elementary charge, channel resistance, and geometric load limits further in Physical Constants.',
    ],
  },
  'standard-model-dynamics': {
    premise: 'How could the substrate’s states and updates produce recognizable field dynamics?',
    pages: [
      ['dynamics-history-cost', 'How do local operations accumulate into the cost of a history?', 'Operational density, workload, operation rate, spatial integration, and Operational Action. Specify counted events, measures, and units.'],
      ['dynamics-survivorship', 'How can repeated filtering favor lower-cost histories?', 'Exponential weights, relative survival, finite-family concentration, finite suppression, limiting concentration, and stationarity.'],
      ['dynamics-events', 'What does an operation look like on the substrate?', 'Glue-class carriers, root reflections, changed-state counts, phase-sensitive comparison, primitive repair events, and the selected readout’s cosine cost.'],
      ['dynamics-fields', 'When can lattice updates be described by continuous fields?', 'Locality, causal stencils, link speed, field dimensions, leading operators, and controlled approximation. Introduce the candidate Lagrangian.'],
      ['dynamics-fermions', 'What algebra is required by the stipulated relativistic dispersion?', 'First-order Hamiltonian and dispersion–Clifford equivalence. Compare approximate Euler steps with exactly norm-preserving evolution.'],
      ['dynamics-chirality', 'Can an update carry the intended modes without unwanted extra modes?', 'One-coin twins, the tested two-coin speed trade-off, and two-sector Wilson/domain-wall construction with complementary chiral modes.'],
      ['dynamics-local-update', 'Can an update preserve probability, finite propagation, and the known vacuum modes?', 'Corrected split update, finite spatial dependence, exact vacuum preservation, first-order consistency, and remaining finite-tick spectral questions.'],
      ['dynamics-mass', 'How does inter-sector coupling change the spectrum?', 'Detuning mass, light and heavy branches, signed multiplicities, and scalar-mediated coupling. Distinguish proved spectra from physical species and mass assignments.'],
      ['dynamics-gauge-connection', 'How can neighboring states interact without a global phase reference?', 'Local phase covariance, transforming links, closed-loop observables, and field-normalization freedom.'],
      ['dynamics-gauge-loops', 'How does a discrete loop cost approach a familiar field term?', 'D₄ triangles, isotropic area tensor, cosine action, controlled Abelian constant-field limit, and normalization.'],
      ['dynamics-scalar', 'What permits a stable, nonzero field value?', 'No-starvation and no-runaway conditions, scalar sign selection, potential minimum, and controlled link expansion. Expose the potential ansatz.'],
      ['dynamics-common', 'What connects the constructions into one physical theory?', 'Toll and Margin’s gravitational proposal, metric response, Einstein–Hilbert target, common carriers, update and normalization, and completion tests.'],
    ],
    notes: [
      'Appendix A’s quantum reconstruction belongs with Least Action as Survivorship. Explain the distinction between statistical history weights and unitary phase evolution. Split this into its own page if necessary.',
      'Scattering, magnetic moment, and vacuum polarization illustrate the response calculations still needed. Cross-link their fuller treatment in Physical Constants.',
      'Use one state passing between neighboring nodes as a recurring illustration, progressively adding cost, phase comparison, chiral components, and loops.',
      'Argument is the physicist’s narrative route. Formal links each result to its Lean statement and explicit assumptions.',
    ],
  },
  'physical-constants': {
    premise: 'Constants as proposed capacity allocations and impedance-matching conditions in one nested architecture.',
    pages: [
      ['constants-nesting', 'How can a system partition and remain coherent?', 'Capacity Partitioning, Reversible Encoding, and Impedance Matching. Reconnect to cells, seedlings, and the bakery.'],
      ['constants-scales', 'What is inherited, and what specifies laboratory units?', 'Substrate invariants, geometric cascade, dimensionless ratios, and the electron-mass anchor.'],
      ['constants-address', 'How much capacity does coordination consume?', 'Coordinate overhead η = 171/172, addressable payload, and bulk transmission versus intrinsic boundary quantities.'],
      ['constants-strong', 'What happens when an interaction saturates the chiral channels?', 'Strong coupling at the Z scale, running to lower energy, and the finite-capacity correction.'],
      ['constants-running', 'How does the proposed geometry determine screening and rigidity?', 'QCD beta coefficients, asymptotic freedom, QED coefficient, and the Z-scale electromagnetic comparison. Identify the empirical screening input.'],
      ['constants-electroweak', 'How is bandwidth divided between time and structural maintenance?', 'System footprint, weak mixing angle, gauge couplings, photon and W/Z interpretation, W-mass comparison, and the symmetric 3/8 precursor.'],
      ['constants-charge', 'How does partitioning assign quark and lepton charges?', 'Appendix B’s channel counts, color dilution, flux balance, fermion hypercharges, and Higgs hypercharge.'],
      ['constants-cp', 'What mismatch is associated with matter–antimatter asymmetry?', 'Jarlskog invariant, causal Toll, golden-ratio projection, and coordinate overhead. Locate the boundary between quark-sector calculation and baryogenesis.'],
      ['constants-strong-cp', 'Why does the paper propose a vanishing strong CP parameter?', 'Both prohibition arguments, their premises, and proposed axion and neutron electric dipole moment tests.'],
      ['constants-interface', 'What sets the proposed Higgs interface capacity?', 'Bare state-slot budget, overhead, spatial and noise corrections, Higgs vacuum expectation value, and Fermi constant.'],
      ['constants-higgs', 'How does the interface regulate its amplitude?', 'Scalar self-coupling, instability parameter, Higgs mass, and regulator impedance versus interaction aperture.'],
      ['constants-electron', 'What is the smallest distinguishable charged state in this construction?', 'Bare floor, electron Yukawa proposal, projection correction, dimensionless prediction, and mass-unit anchor.'],
      ['constants-gravity', 'Why does the proposed bulk interaction appear so weak?', 'Residual bandwidth, centroid depth, attenuation, electron-normalized coupling, Planck scale, and hierarchy.'],
      ['constants-vacuum-energy', 'What sets the energy density of remaining bulk fluctuations?', 'Matter versus lattice floors, minimum bulk excitation, mode count, vacuum energy density, and comparison with Planck density.'],
      ['constants-budget', 'Do the constants form a consistent network?', 'Global solvency and impedance matching across the nested architecture.'],
      ['constants-audits', 'How does the paper test the proposed network?', 'The nine-observable fit, dependent quantities, and experimental and theoretical audits.'],
    ],
    notes: [
      'Expose the dependency graph in Formal, including independent comparisons versus algebraic consequences.',
      'Track the bridge from paper 2’s common-response and normalization requirements to paper 3’s numerical identifications. Map the steps to Lean results and axioms.',
      'Cross-link detailed mixing to The Flavor Sector, lifetimes to Particles and Decay, and cosmic evolution to Cosmology.',
    ],
  },
  'information-transfer': {
    premise: 'Why quark mixing is hierarchical while neutrino mixing is broadly distributed, in the paper’s proposed geometry of transfer.',
    pages: [
      ['flavor-transfer', 'How can information move between nested partitions?', 'Adjacent Transfer, Escalation, and Direct Routing. Animate each route, structural mismatch, and cost.'],
      ['flavor-geometry', 'What does a mixing matrix describe in this framework?', 'Generations as geometric tiers, deformation between tiers, and the Geometric Priority Principle: transition geometry constrains the mass spectrum.'],
      ['flavor-cabibbo', 'What limits mixing between the first two tiers?', 'Interface cost, identity lock, remaining chiral bandwidth, and the proposed Cabibbo aperture.'],
      ['flavor-third-generation', 'Why are transitions to the third generation differently suppressed?', 'Dimensional promotion versus bypassing the intermediate tier. Derive the proposed Vcb and s13 expressions in Formal.'],
      ['flavor-quark-cp', 'How does the geometry produce a phase offset?', 'Boundary and interaction components, complex-plane representation, and angular misalignment.'],
      ['flavor-sterile', 'Where does the paper place the apparent missing probability?', 'Temporal resolution, proposed 1/688 deficit, reference channel, structural vacancy versus propagating particle.'],
      ['flavor-ckm', 'How do the inputs determine the remaining CKM entries?', 'Parameterization, normalization, interference, full matrix, unitarity triangle, and Wolfenstein parameters.'],
      ['flavor-cp-budget', 'How does this calculation connect to Physical Constants?', 'Geometric Jarlskog budget versus the invariant from CKM entries. Track coordinate overhead and the Unitarity Tax.'],
      ['flavor-neutrinos', 'What changes for a carrier without a localized boundary lock?', 'Phonon proposal, solar mixing, golden-ratio aperture, reactor mixing, and color-sector cross-talk.'],
      ['flavor-neutrino-phase', 'Why departure from equal mixing and a particular neutrino phase?', 'Bare bisection, bulk strain, atmospheric octant, and proposed golden-angle phase.'],
      ['flavor-pmns', 'What does the complete neutrino pattern look like?', 'Assemble PMNS and visually compare its distribution with CKM.'],
      ['flavor-mass', 'Where should a mass-ratio relation work or fail?', 'Impedance matching, GST, heavy-quark mass aperture, empirical mass anchor, charged-lepton identity, and gauge–flavor capacity relation.'],
      ['flavor-tests', 'Which observations test the proposed structure?', 'Individual flavor comparisons and tests of CKM normalization, leptonic CP, atmospheric mixing, and neutrinoless double-beta decay. Reconcile total chi-square, reduced value, and observable count before reproducing the headline fit.'],
    ],
    notes: [
      'Use three tiers and three routes as the visual language. Populate the routes with quark transitions, then replace localized knots with distributed waves for the neutrino proposal.',
      'Track amplitudes versus probabilities and distinguish unitary parameterizations, dressed active matrices, and proposed extended matrices.',
      'Formal should connect each mathematical statement to the relevant Lean declaration and its assumptions.',
    ],
  },
  decay: {
    premise: 'Open with a muon: it has the same electric charge as an electron, yet it decays into an electron and two neutrinos. Follow one muon, then show a population to introduce mean lifetime. Paper V proposes that a particle persists by repeating a routing protocol on the vacuum substrate. Introduce the distinction between the structural cost associated with mass and the ongoing Toll of maintaining the pattern. A simple diagram should show the pattern, the route out, and the products that carry away energy and conserved quantities.',
    pages: [
      ['decay-particle', 'What persists when a particle moves?', 'Map all six pillars onto a particle in Meyer’s model. Diagram a transfer between substrate sites to introduce spin as phase tracking, color as internal routing, and charge as a footprint at the boundary.'],
      ['decay-channels', 'How does the model fill its sixteen channels?', 'Lay out the electron, neutrino, up-type, and down-type routing families. Show how color and chirality populate the table and why one slot serves as a reference state. Link to the Flavor Sector’s sterile-channel page.'],
      ['decay-generations', 'Why do particles that share a protocol come in generations?', 'Chart the proposed resonance tiers by family, including skipped tiers and the capacity limit.'],
      ['decay-fermion-mass', 'How does the paper calculate a particle’s mass from its routing geometry?', 'Work through the electron, muon, and top quark, identifying inputs and calculated outputs. Put the full fermion spectrum and the measurement comparison in Argument and Formal.'],
      ['decay-composites', 'How can quarks form a closed subsystem?', 'Compare baryon closure across three internal color directions with meson closure through a quark–antiquark pair. Use this as the example of partitioned persistence and distinguish closure from lifetime. Give the proposed Yang–Mills mass gap argument a focused treatment here.'],
      ['decay-composite-mass', 'What contributes to the mass of a proton or neutron?', 'Work the two ledgers side by side: static geometry, ongoing Toll, vacuum Margin, and the proposed charge correction. Follow with the proton radius calculation and label its mass input.'],
      ['decay-stability', 'What makes a decay route possible?', 'Introduce the topological lock. Compare the electron and the model’s proposed proton stability with the muon’s available channel. Explain the difference between an allowed set of products and a mechanism that connects it to the initial state.'],
      ['decay-rate', 'What sets the rate once a route is available?', 'Separate coupling to the exit interface from the phase space available to the products. Use muon decay to explain fifth-power mass scaling and identify the muon lifetime as an empirical anchor where the paper uses it. Include the proposed W/Z width ratio as a separate comparison.'],
      ['decay-half-life', 'How can a population have a predictable half-life when individuals decay at different times?', 'Animate identical particles encountering different fluctuations. Explain the proposed deterministic trigger and state the statistical assumptions needed for exponential survival.'],
      ['decay-lifetime-regimes', 'Why are particle lifetimes spread across so many orders of magnitude?', 'Chart representative strong, electromagnetic, weak, and further suppressed weak decays on a logarithmic scale. Mark the top quark as a special case because its available channel changes the scaling argument.'],
      ['decay-measurement', 'Could the way we measure a particle change the result?', 'Compare what the neutron beam and bottle experiments measure, then trace the proposed boundary effect and the predicted lifetime shift. Cross-link the quark mass and neutrino measurement proposals.'],
      ['decay-tests', 'What observations would test Paper V?', 'Collect the strict normal neutrino mass ordering, the neutron lifetime shift, and the mass and lifetime residuals. Identify empirical anchors, inputs inherited from earlier papers, and predictions calculated here.'],
    ],
    notes: [
      'Keep the Overview tabs colloquial and equation-free. Use Argument for the paper’s reasoning and diagrams, and Formal for the mathematical steps, assumptions, and reproducible calculations.',
      'For the Yang–Mills mass gap, distinguish the positive cost of a closed color excitation in Meyer’s model from the mathematical requirements of constructing the four-dimensional quantum Yang–Mills theory and proving a positive spectral gap.',
      'Reconcile the two accounts of top-quark lifetime, one using two-body emission of a real W and the other invoking fifth-power scaling. Reproduce each contribution to the proton mass and identify which expressions produce the reported values.',
      'Close with a bridge to Cosmology through the paper’s proposal that persistent matter strains the substrate.',
    ],
  },
  cosmos: {
    premise: 'Open with two estimates of today’s expansion rate. One comes from fitting a cosmological model to the early universe’s light, and the other comes from nearby distances and redshifts. Introduce Meyer’s question: could matter loading a finite-capacity vacuum affect both expansion and clustering? Use a paired graphic to show the two proposed shifts, then preview the primordial universe and black holes as two other places where finite capacity enters the argument.',
    pages: [
      ['cosmos-arrow-of-time', 'How does the universe acquire a direction of time in the model?', 'Diagram the proposed transition from 32 symmetric degrees of freedom to 16 active chiral channels. Explain why Meyer identifies this initialization with inflation and what dynamics would be needed to connect the two.'],
      ['cosmos-first-light', 'What can the cosmic microwave background tell us about primordial fluctuations?', 'Explain how the strength of fluctuations varies with scale. Cover the proposed spectral tilt and zero primordial tensor contribution, including what evidence could challenge each claim.'],
      ['cosmos-matter-survived', 'Where could the matter–antimatter imbalance come from?', 'Trace the proposed bias from the CP phase to the baryon-to-photon ratio. Link back to the Flavor Sector and explain where geometric dilution enters.'],
      ['cosmos-matter-radiation', 'When did the densities of matter and radiation become equal?', 'Draw two falling curves on a cosmic timeline. Show how the paper estimates the crossover and why it chooses equality as the breakpoint in its proposed observational test.'],
      ['cosmos-vacuum-load', 'What contributes to the vacuum’s proposed load?', 'Build the factor from the channel term, the boundary term, and the reserved coordinate slot. Connect the third term to the earlier payload budget. Explain why these ratios are dimensionless and identify the external reference rate used for the rescaling.'],
      ['cosmos-observable-shifts', 'How does one factor change both expansion and clustering?', 'Use a slider to move the two estimates together under the paper’s rules. The revised comparisons give about 73.03 km/s/Mpc and 0.768 from the stated inputs. Derive the invariant product and identify which uncertainties are propagated.'],
      ['cosmos-capacity-gravity', 'How would gravity behave as local capacity fills?', 'Plot the proposed refractive response. Use a diffuse cloud and a compact star of the same mass to illustrate the paper’s proposed observational test.'],
      ['cosmos-black-hole-boundary', 'What happens when the substrate runs out of room for an independent input?', 'Show the proposed horizon as a saturation boundary and state the finite reversible storage result. Identify the physical steps needed to connect buffering or reflection to Hawking radiation and information recovery.'],
      ['cosmos-horizon-entropy', 'Why would entropy scale with horizon area?', 'Tile a horizon with equal-area cells and count their configurations. Derive area proportionality for independent cells, then examine what remains to recover the physical entropy coefficient and Hawking temperature.'],
      ['cosmos-dark-matter', 'Could the substrate account for the effects attributed to dark matter?', 'Show the proposed comparison between substrate degrees of freedom and fermion states. Follow the abundance calculation with the question of what the model would predict for lensing and structure growth.'],
      ['cosmos-dark-energy', 'Could changing load alter the effective dark energy?', 'Connect the vacuum energy floor to the proposed effect of changing load. Show what an evolution law needs to supply to yield a redshift-dependent prediction.'],
      ['cosmos-neutrino-mass', 'Which aspect of neutrino mass does cosmology probe in this model?', 'Revisit Paper V’s distinction between freely propagating neutrinos and neutrinos interacting through the weak interface. Connect the proposed mass difference to Paper VI’s structure-growth test.'],
      ['cosmos-tests', 'How could observations test the full cosmological proposal?', 'Compare with the ΛCDM baseline. Outline a joint test of expansion and growth and independent tests from primordial fluctuations, compact objects, and neutrino measurements. Explain what the paper’s Planck, SH0ES, and DES reference datasets constrain.'],
    ],
    notes: [
      'Make the load slider the centerpiece. Each setting moves the two estimates in opposite directions. Use an equation-free Overview, show the proposed rules and their motivation in Argument, and use Formal for the calculations, Lean results, and assumptions.',
      'Use the revised three-term load of 1491/1376. Apply the reserved-coordinate term once. Show which numerical values are empirical inputs, which follow from the stated rules, and which require a dynamical model or a joint fit.',
      'Give the strong-field pages the same treatment. The finite storage and independent-cell results follow from specified assumptions. A spacetime metric, radiation mechanism, information recovery, and physical entropy normalization each require a further derivation.',
    ],
  },
};

function createPhysicsOutline(id, language) {
  const outline = physicsOutlines[id];
  const root = document.createElement('section');
  root.className = 'physics-outline';
  root.lang = 'en';
  root.dir = 'ltr';
  const make = (tag, text) => Object.assign(document.createElement(tag), {textContent: text});
  root.append(make('p', 'Working outline · This page will become the section’s narrative overview.'),
    make('p', outline.premise));
  const list = document.createElement('ol');
  for (const [pageId, question, coverage] of outline.pages) {
    const item = document.createElement('li');
    const heading = document.createElement('h2');
    const link = make('a', english.titles[pageId]);
    link.href = route(language, pageId);
    heading.append(link);
    item.append(heading, make('p', question), make('p', coverage));
    list.append(item);
  }
  const summaryId = physicsPaperExcerpts[id].prefix + 'summary';
  const item = document.createElement('li');
  const heading = make('h2', '');
  const summaryLink = make('a', english.titles[summaryId]);
  summaryLink.href = route(language, summaryId, 'application');
  heading.append(summaryLink);
  item.append(heading, make('p', 'Read the paper’s conclusion in Application.'));
  list.append(item);
  root.append(list, make('h2', 'Editorial notes'));
  const notes = document.createElement('ul');
  outline.notes.forEach(text => notes.append(make('li', text)));
  root.append(notes);
  return root;
}
