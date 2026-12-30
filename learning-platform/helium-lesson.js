const heliumLesson = {
  en: {
    overview: [
      'What has to persist? Start with neutral helium and shine light on it. If the atom absorbs enough energy to lose one electron, it becomes a positively charged helium ion. It still has the same nucleus with two protons, and one electron remains bound. Helium persists. Neutrality is lost.',
      'The nucleus is a persistent subsystem. It keeps its identity while the whole loses a property of its own. The interface tells us what can cross the atomic boundary: light can transfer energy in, and an electron can leave. We can reason about the event from those exchanges.',
    ],
    application: [
      'Consider three separate encounters, each starting with a neutral helium atom in its ground state. For each outcome, predict whether the system is still helium, still neutral, and still bound. Then reveal the answer.',
    ],
    formal: [
      'Take neutral helium in its ground state as the zero of energy. The first ionization threshold is about 24.59 eV above it. A bound excited level at about 21.22 eV leaves roughly 3.37 eV to the same threshold.',
      'That gap does two jobs in this reading. Margin measures how far the current state is from losing an electron. Toll is the minimum energy required to remove one from that state. A single photon with enough energy makes ionization energetically possible. Whether it occurs depends on the interaction.',
    ],
    caption: 'One possible outcome when light transfers energy',
    states: [
      ['Before · Neutral helium (He)', 'Two bound electrons'],
      ['After ionization · Helium ion (He⁺)', 'One bound electron · one electron escaped'],
    ],
    nucleus: 'Same nucleus · two protons',
    pillars: [
      'The nucleus and bound electrons whose interactions support a bound atom.',
      'The physical organization that carries the distinctions we track. Two protons identify helium, and two bound electrons make it neutral.',
      'Electromagnetic interaction with light allows energy to be exchanged.',
      'Conservation laws and quantum transition rules passively constrain the possible changes.',
      'The minimum energy required to remove an electron from the current state.',
      'The energy gap from the current state to the ionization threshold.',
    ],
    trials: [
      ['The encounter produces no transition', 'It remains neutral, bound helium in its ground state.'],
      ['The atom is excited and both electrons remain bound', 'It is still neutral, bound helium. Its higher energy puts it closer to ionization, reducing its Margin.'],
      ['The atom is ionized and one electron escapes', 'It is still helium, with one bound electron. Its charge is now +1, so neutrality has been lost.'],
    ],
    energyTitle: 'Selected helium energy levels',
    energyHeaders: ['State or threshold', 'Energy above ground state (eV)'],
    levels: ['Neutral ground state', 'Selected bound excited state', 'First ionization threshold'],
    source: 'NIST helium ionization and excitation data',
  },
  es: {
    overview: [
      '¿Qué debe perdurar? Empieza con helio neutro e ilumínalo. Si el átomo absorbe suficiente energía para perder un electrón, se convierte en un ion de helio con carga positiva. Conserva el mismo núcleo con dos protones y un electrón sigue ligado. El helio perdura. La neutralidad se pierde.',
      'El núcleo es un subsistema persistente. Conserva su identidad aunque el conjunto pierda una propiedad propia. La interfaz indica qué puede cruzar el límite atómico: la luz puede transferir energía al átomo y un electrón puede escapar. Esos intercambios bastan para analizar el suceso.',
    ],
    application: [
      'Considera tres encuentros independientes. En cada uno, el átomo de helio comienza neutro y en su estado fundamental. Predice si sigue siendo helio, si sigue siendo neutro y si queda ligado. Luego revela la respuesta.',
    ],
    formal: [
      'Toma el estado fundamental del helio neutro como cero de energía. El primer umbral de ionización está unos 24,59 eV por encima. Un nivel excitado ligado a unos 21,22 eV deja unos 3,37 eV hasta ese mismo umbral.',
      'Esa diferencia cumple dos funciones. El Margen mide lo lejos que está el estado actual de perder un electrón. El Coste es la energía mínima necesaria para extraerlo de ese estado. Un fotón con suficiente energía hace posible la ionización. Que ocurra depende de la interacción.',
    ],
    caption: 'Un posible resultado cuando la luz transfiere energía',
    states: [
      ['Antes · Helio neutro (He)', 'Dos electrones ligados'],
      ['Tras la ionización · Ion de helio (He⁺)', 'Un electrón ligado · un electrón escapó'],
    ],
    nucleus: 'El mismo núcleo · dos protones',
    pillars: [
      'El núcleo y los electrones ligados, cuyas interacciones mantienen unido el átomo.',
      'La organización física que conserva las distinciones que seguimos. Dos protones identifican al helio y dos electrones ligados lo hacen neutro.',
      'La interacción electromagnética con la luz permite intercambiar energía.',
      'Las leyes de conservación y las reglas de transición cuántica limitan de forma pasiva los cambios posibles.',
      'La energía mínima necesaria para extraer un electrón del estado actual.',
      'La diferencia de energía entre el estado actual y el umbral de ionización.',
    ],
    trials: [
      ['El encuentro no produce una transición', 'Sigue siendo helio neutro y ligado en su estado fundamental.'],
      ['El átomo se excita y ambos electrones siguen ligados', 'Sigue siendo helio neutro y ligado. Su mayor energía lo acerca a la ionización y reduce el Margen.'],
      ['El átomo se ioniza y escapa un electrón', 'Sigue siendo helio, con un electrón ligado. Su carga ahora es +1, así que pierde la neutralidad.'],
    ],
    energyTitle: 'Niveles de energía seleccionados del helio',
    energyHeaders: ['Estado o umbral', 'Energía sobre el estado fundamental (eV)'],
    levels: ['Estado fundamental neutro', 'Estado excitado ligado seleccionado', 'Primer umbral de ionización'],
    source: 'Datos de ionización y excitación del helio del NIST',
  },
  ar: {
    overview: [
      'ما الذي يجب أن يستمر؟ ابدأ بذرة هيليوم متعادلة وسلّط عليها ضوءًا. إذا امتصّت طاقة كافية لفقد إلكترون، صارت أيون هيليوم موجب الشحنة. وتحتفظ بالنواة نفسها ذات البروتونين ويبقى فيها إلكترون مرتبط. يستمر الهيليوم ويفقد التعادل.',
      'النواة نظام فرعي مستمر. فهي تحتفظ بهويتها بينما يفقد النظام ككلّ خاصية من خصائصه. وتبيّن الواجهة ما يمكنه عبور حدود الذرة: قد ينقل الضوء طاقة إلى الداخل وقد يخرج إلكترون. ويمكن تحليل الحدث من خلال هذين التبادلين.',
    ],
    application: [
      'تأمّل ثلاث حالات مستقلّة تبدأ كلّ منها بذرة هيليوم متعادلة في حالتها الأرضية. توقّع في كل حالة ما إذا كان النظام يظلّ هيليومًا ومتعادلًا ومرتبطًا، ثم اكشف الإجابة.',
    ],
    formal: [
      'اتخذ الحالة الأرضية للهيليوم المتعادل نقطة الصفر للطاقة. تقع عتبة التأيّن الأولى فوقها بنحو ٢٤٫٥٩ إلكترون فولت. وتفصل مستوىً مثارًا مرتبطًا عند ٢١٫٢٢ إلكترون فولت عن العتبة نفسها نحو ٣٫٣٧ إلكترون فولت.',
      'تؤدي فجوة الطاقة وظيفتين هنا. يقيس الهامش بُعد الحالة الراهنة عن فقد إلكترون. والكلفة هي أقلّ طاقة لازمة لتحرير إلكترون من تلك الحالة. ويجعل فوتون واحد بطاقة كافية التأيّن ممكنًا من ناحية الطاقة، أما حدوثه فيعتمد على التفاعل.',
    ],
    caption: 'نتيجة محتملة عندما ينقل الضوء طاقة',
    states: [
      ['قبل التأيّن · هيليوم متعادل (He)', 'إلكترونان مرتبطان'],
      ['بعد التأيّن · أيون هيليوم (He⁺)', 'إلكترون مرتبط وإلكترون غادر الذرة'],
    ],
    nucleus: 'النواة نفسها · بروتونان',
    pillars: [
      'النواة والإلكترونات المرتبطة التي تبقي تفاعلاتها الذرة مترابطة.',
      'البنية المادية التي تجسّد الفروق التي نتتبّعها. يحدّد البروتونان عنصر الهيليوم ويجعله الإلكترونان المرتبطان متعادلًا.',
      'يتيح التفاعل الكهرومغناطيسي مع الضوء تبادل الطاقة.',
      'تقيّد قوانين الحفظ وقواعد الانتقال الكمومي التغيّرات الممكنة تلقائيًا.',
      'أقلّ طاقة لازمة لتحرير إلكترون من الحالة الحالية.',
      'فجوة الطاقة بين الحالة الحالية وعتبة التأيّن.',
    ],
    trials: [
      ['لا يحدث انتقال', 'يبقى هيليومًا متعادلًا ومرتبطًا في حالته الأرضية.'],
      ['تُثار الذرة ويبقى الإلكترونان مرتبطَين', 'يبقى الهيليوم متعادلًا ومرتبطًا. وتقرّبه طاقته الأعلى من التأيّن، فينخفض الهامش.'],
      ['تتأيّن الذرة ويخرج إلكترون', 'يبقى هيليومًا وفيه إلكترون مرتبط. تصبح شحنته ‎+١‎ ويفقد تعادله.'],
    ],
    energyTitle: 'مستويات مختارة لطاقة الهيليوم',
    energyHeaders: ['الحالة أو العتبة', 'الطاقة فوق الحالة الأرضية (إلكترون فولت)'],
    levels: ['الحالة الأرضية المتعادلة', 'حالة مثارة مرتبطة مختارة', 'عتبة التأيّن الأولى'],
    source: 'بيانات المعهد الوطني للمعايير والتقنية عن تأيّن الهيليوم وإثارته',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(heliumLesson)) {
  locales[language].content ??= {};
  locales[language].content.helium = {overview, application, formal};
}

function createHeliumFigure(language, depth) {
  const lesson = heliumLesson[language];
  const section = makeHeliumElement('div');
  section.className = 'helium-figure';
  if (depth === 'overview') {
    const figure = makeHeliumElement('figure');
    figure.className = 'helium-figure';
    const states = makeHeliumElement('div');
    states.className = 'helium-states';
    for (const [title, electrons] of lesson.states) {
      const state = makeHeliumElement('div');
      state.className = 'helium-state';
      const nucleus = makeHeliumElement('span', lesson.nucleus);
      nucleus.className = 'helium-nucleus';
      state.append(makeHeliumElement('strong', title), nucleus, makeHeliumElement('span', electrons));
      states.append(state);
    }
    figure.append(makeHeliumElement('figcaption', lesson.caption), states);
    const pillars = makeHeliumElement('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(makeHeliumElement('dt', pillar), makeHeliumElement('dd', lesson.pillars[index])));
    section.append(figure, pillars);
  } else if (depth === 'application') {
    for (const [prompt, answer] of lesson.trials) {
      const details = makeHeliumElement('details');
      details.append(makeHeliumElement('summary', prompt), makeHeliumElement('p', answer));
      section.append(details);
    }
  } else {
    const table = makeHeliumElement('table');
    const head = makeHeliumElement('thead');
    const headers = makeHeliumElement('tr');
    headers.append(...lesson.energyHeaders.map(label => makeHeliumElement('th', label)));
    head.append(headers);
    const body = makeHeliumElement('tbody');
    const format = new Intl.NumberFormat(language, {maximumFractionDigits: 2}).format;
    [0, 21.22, 24.59].forEach((energy, index) => {
      const row = makeHeliumElement('tr');
      row.append(makeHeliumElement('th', lesson.levels[index]), makeHeliumElement('td', format(energy)));
      body.append(row);
    });
    table.append(makeHeliumElement('caption', lesson.energyTitle), head, body);
    const citation = makeHeliumElement('p');
    citation.append(link(lesson.source, 'https://physics.nist.gov/cgi-bin/Ionization/atom.php?element=He'));
    section.append(table, citation);
  }
  return section;
}

function makeHeliumElement(tag, text = '') {
  return Object.assign(document.createElement(tag), {textContent: text});
}
