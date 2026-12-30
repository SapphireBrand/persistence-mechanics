const civicScenarios = [
  {needs: [12, 8], reserve: 0},
  {needs: [12, 12], reserve: 0},
  {needs: [12, 12], reserve: 4},
];

const civicLesson = {
  en: {
    overview: [
      'A town makes decisions about shared services. Widen the boundary and the same six pillars appear again. A region coordinates services across towns. A nation coordinates across regions. The European Union adds a fourth scale for shared functions that member countries have agreed to carry out together.',
      'The architecture repeats. The job changes. A regional Map must show needs and resources across towns, and its Protocol must carry requests and commitments between them. Each town keeps its own six pillars as it participates in the larger system.',
    ],
    application: [
      'Two regions each have ten units of emergency equipment. Compare a shock that hits one region harder with a shock that hits both. Assume the equipment is interchangeable and can reach the people who need it in time.',
      'A transfer can solve a local shortage by moving equipment already available elsewhere. At the national boundary that move leaves the total unchanged. A sharing agreement is Protocol. The authority that allocates equipment is Governor. Margin is the equipment actually available beyond the needs at the boundary you are counting.',
    ],
    formal: [
      'For a chosen boundary and shock interval, count each usable resource once. Compare what can be delivered in time with all concurrent needs within that boundary. A positive balance is remaining Margin for that scenario. A negative balance is a shortfall. Internal transfers change the local balances and cancel when summed across the enclosing boundary. A reserve adds to the usable total if it is distinct from the resources already counted.',
      'These are functional scales. Actual administrative structures vary. The EU exercises powers conferred by member countries in the treaties. Outside exclusive EU competence, subsidiarity asks whether the objective can be sufficiently achieved by member countries and whether action at Union scale would achieve it better.',
    ],
    columns: ['Pillar', 'Town', 'Region or state', 'Nation', 'European Union'],
    caption: 'The same six pillars at four civic scales',
    rows: [
      ['Local crews, streets, and public facilities.', 'Regional agencies, highways, and service networks.', 'National institutions, infrastructure, and productive resources.', 'EU institutions and resources committed to shared functions.'],
      ['Addresses, utility maps, and local service needs.', 'Regional inventories, forecasts, and budgets.', 'Census, economic statistics, and national risk assessments.', 'Comparable statistics and records of common programs.'],
      ['Service requests, local transactions, and notices.', 'Shared standards and reporting among towns.', 'Coordination across regions and nationwide reporting.', 'Common procedures and channels for coordination among member countries.'],
      ['Local ordinances and budget decisions.', 'Regional rules, budgets, and decisions on shared services.', 'National laws, budgets, and decisions on nationwide matters.', 'Treaties and EU institutions acting within conferred powers.'],
      ['Labor and materials for local services.', 'Work and resources to maintain regional networks.', 'Work and resources to sustain national institutions and infrastructure.', 'Funding and work to run common programs and administer shared rules.'],
      ['Spare crews, equipment, or funds above the town’s needs.', 'Reserves available beyond simultaneous needs across the region.', 'Strategic stocks and spare production beyond simultaneous national needs.', 'Reserves available for shared functions after concurrent needs across the Union are accounted for.'],
    ],
    choiceLabel: 'Emergency equipment scenario',
    choices: ['Uneven demand', 'Both regions short', 'Both regions short, with a separate reserve'],
    demandLabels: ['Region A needs', 'Region B needs', 'Separate reserve', 'National balance'],
    outcomes: [
      'Region B can send two units to Region A. Both meet their needs and the nation has no spare equipment left.',
      'Each region is short by two. The nation is short by four. Moving equipment would shift the shortage between regions.',
      'Four separately held units cover the combined shortfall. The reserve is used up, leaving no remaining national Margin for this shock.',
    ],
    source: 'Treaty on European Union, Article 5',
  },
  es: {
    overview: [
      'Un pueblo toma decisiones sobre servicios compartidos. Al ampliar el límite reaparecen los seis pilares. Una región coordina servicios entre pueblos. Una nación coordina a sus regiones. La Unión Europea añade una cuarta escala para funciones que sus países han acordado realizar en común.',
      'La arquitectura se repite y la función cambia. El Mapa regional debe mostrar necesidades y recursos entre pueblos, y el Protocolo debe transmitir solicitudes y compromisos. Cada pueblo conserva sus seis pilares mientras participa en el sistema mayor.',
    ],
    application: [
      'Dos regiones tienen diez unidades de equipo de emergencia cada una. Compara un impacto que afecta más a una región con otro que golpea a ambas. Supón que el equipo es intercambiable y puede llegar a tiempo.',
      'Un traslado puede resolver una carencia local con equipo que ya está disponible en otra región. En el límite nacional el total sigue igual. Un acuerdo para compartir es Protocolo. La autoridad que reparte es Gobernador. El Margen es el equipo disponible por encima de las necesidades del ámbito que se analiza.',
    ],
    formal: [
      'Para un límite y período dados, cuenta una sola vez cada recurso utilizable. Compara lo que puede entregarse a tiempo con todas las necesidades simultáneas dentro de ese límite. Un saldo positivo es el Margen restante en ese caso. Uno negativo es un déficit. Los traslados internos cambian los saldos locales y se cancelan al sumarlos en el ámbito mayor. Una reserva aumenta el total utilizable si es distinta de los recursos ya contados.',
      'Son escalas funcionales. Las estructuras administrativas varían. La UE ejerce las competencias que le atribuyen los Estados miembros en los tratados. Fuera de sus competencias exclusivas, la subsidiariedad pregunta si los países miembros pueden alcanzar suficientemente el objetivo y si se alcanzaría mejor a escala de la Unión.',
    ],
    columns: ['Pilar', 'Pueblo', 'Región o estado', 'Nación', 'Unión Europea'],
    caption: 'Los mismos seis pilares en cuatro escalas cívicas',
    rows: [
      ['Equipos locales, calles e instalaciones públicas.', 'Agencias regionales, carreteras y redes de servicios.', 'Instituciones, infraestructura y recursos productivos nacionales.', 'Instituciones de la UE y recursos destinados a funciones comunes.'],
      ['Direcciones, mapas de redes y necesidades locales.', 'Inventarios, previsiones y presupuestos regionales.', 'Censo, estadísticas económicas y evaluaciones de riesgos nacionales.', 'Estadísticas comparables y registros de programas comunes.'],
      ['Solicitudes de servicios, transacciones locales y avisos.', 'Normas comunes e informes entre pueblos.', 'Coordinación entre regiones e informes nacionales.', 'Procedimientos y canales comunes de coordinación entre Estados miembros.'],
      ['Ordenanzas y decisiones sobre el presupuesto local.', 'Normas y presupuestos regionales y decisiones sobre servicios comunes.', 'Leyes, presupuestos y decisiones nacionales.', 'Tratados e instituciones de la UE que actúan dentro de las competencias atribuidas.'],
      ['Trabajo y materiales para prestar servicios locales.', 'Trabajo y recursos para mantener las redes regionales.', 'Trabajo y recursos para sostener instituciones e infraestructura nacionales.', 'Fondos y trabajo para programas comunes y administración de normas compartidas.'],
      ['Equipos, materiales o fondos que exceden las necesidades del pueblo.', 'Reservas por encima de las necesidades simultáneas de la región.', 'Existencias estratégicas y producción adicional por encima de las necesidades simultáneas del país.', 'Reservas para funciones comunes tras contar las necesidades simultáneas de la Unión.'],
    ],
    choiceLabel: 'Situación del equipo de emergencia',
    choices: ['Demanda desigual', 'Déficit en ambas regiones', 'Déficit en ambas regiones con reserva aparte'],
    demandLabels: ['Necesita la región A', 'Necesita la región B', 'Reserva aparte', 'Saldo nacional'],
    outcomes: [
      'La región B puede enviar dos unidades a la región A. Las dos cubren sus necesidades y al país no le queda equipo de sobra.',
      'A cada región le faltan dos unidades. Al país le faltan cuatro. El traslado solo desplazaría el déficit entre regiones.',
      'Cuatro unidades de una reserva propia cubren el déficit conjunto. La reserva se agota y no queda Margen nacional para este impacto.',
    ],
    source: 'Tratado de la Unión Europea, artículo 5',
  },
  ar: {
    overview: [
      'تتّخذ البلدة قرارات بشأن خدماتها المشتركة. وإذا وسّعنا الحدود ظهرت الركائز الست من جديد. ينسّق الإقليم الخدمات بين البلدات، وتنسّق الدولة بين الأقاليم. ويضيف الاتحاد الأوروبي مقياسًا رابعًا للمهام التي اتّفقت دوله الأعضاء على أدائها معًا.',
      'تتكرّر البنية وتتغيّر الوظيفة. يجب أن تبيّن خريطة الإقليم الاحتياجات والموارد بين البلدات، وأن ينقل البروتوكول الطلبات والالتزامات بينها. وتحتفظ كل بلدة بركائزها الست داخل النظام الأكبر.',
    ],
    application: [
      'لدى إقليمين عشر وحدات من معدات الطوارئ لكلّ منهما. قارن اضطرابًا أشدّ في أحد الإقليمين باضطراب يصيبهما معًا. افترض أن الوحدات متكافئة ويمكن إيصالها في الوقت المناسب.',
      'يمكن للنقل أن يسدّ نقصًا محليًا بمعدات متاحة أصلًا في مكان آخر. وعند حدود الدولة يبقى المجموع كما هو. اتّفاق المشاركة بروتوكول، والجهة التي تخصّص المعدات ضابط. والهامش هو المعدات المتاحة فوق احتياجات النطاق الذي تحسبه.',
    ],
    formal: [
      'حدّد الحدود وفترة الاضطراب، واحسب كل مورد صالح للاستخدام مرة واحدة. قارن ما يمكن إيصاله في الوقت المناسب بجميع الاحتياجات المتزامنة داخل تلك الحدود. الرصيد الموجب هامش متبقٍّ في هذه الحالة، والسالب عجز. تغيّر عمليات النقل الداخلية الأرصدة المحلية وتتلاشى آثارها عند جمعها على المقياس الأوسع. ويزيد الاحتياطي المجموع القابل للاستخدام إذا كان منفصلًا عن الموارد المحتسبة.',
      'هذه مقاييس وظيفية، وتختلف الهياكل الإدارية. يمارس الاتحاد الأوروبي الصلاحيات التي تمنحها له الدول الأعضاء في المعاهدات. وفي المجالات التي لا ينفرد فيها بالاختصاص، ينظر مبدأ التفريع في مدى كفاية عمل الدول الأعضاء وفي إمكان تحقيق الهدف على نحو أفضل على مستوى الاتحاد.',
    ],
    columns: ['الركيزة', 'البلدة', 'الإقليم أو الولاية', 'الدولة', 'الاتحاد الأوروبي'],
    caption: 'الركائز الست نفسها عند أربعة مقاييس مدنية',
    rows: [
      ['فرق العمل المحلية والشوارع والمرافق العامة.', 'الهيئات الإقليمية والطرق وشبكات الخدمات.', 'المؤسسات والبنية التحتية والموارد الإنتاجية الوطنية.', 'مؤسسات الاتحاد والموارد المخصّصة للمهام المشتركة.'],
      ['العناوين وخرائط المرافق واحتياجات الخدمات المحلية.', 'قوائم الموارد والتوقّعات والميزانيات الإقليمية.', 'التعداد والإحصاءات الاقتصادية وتقييمات المخاطر الوطنية.', 'إحصاءات قابلة للمقارنة وسجلات البرامج المشتركة.'],
      ['طلبات الخدمات والمعاملات المحلية والإشعارات.', 'معايير مشتركة وتقارير بين البلدات.', 'التنسيق بين الأقاليم والتقارير الوطنية.', 'إجراءات وقنوات مشتركة للتنسيق بين الدول الأعضاء.'],
      ['اللوائح وقرارات الميزانيات المحلية.', 'القواعد والميزانيات الإقليمية وقرارات الخدمات المشتركة.', 'القوانين والميزانيات والقرارات ذات النطاق الوطني.', 'المعاهدات ومؤسسات الاتحاد العاملة ضمن الصلاحيات الممنوحة.'],
      ['العمل والمواد اللازمة لتشغيل الخدمات المحلية.', 'العمل والموارد اللازمة لصيانة الشبكات الإقليمية.', 'العمل والموارد اللازمة لاستمرار المؤسسات والبنية التحتية الوطنية.', 'التمويل والعمل اللازمان للبرامج المشتركة وإدارة قواعدها.'],
      ['فرق أو معدات أو أموال إضافية فوق احتياجات البلدة.', 'احتياطيات فوق الاحتياجات المتزامنة في الإقليم.', 'مخزون استراتيجي وإنتاج احتياطي فوق الاحتياجات الوطنية المتزامنة.', 'احتياطيات للمهام المشتركة بعد احتساب الاحتياجات المتزامنة في الاتحاد.'],
    ],
    choiceLabel: 'حالة معدات الطوارئ',
    choices: ['طلب غير متساوٍ', 'عجز في الإقليمين', 'عجز في الإقليمين مع احتياطي منفصل'],
    demandLabels: ['حاجة الإقليم أ', 'حاجة الإقليم ب', 'الاحتياطي المنفصل', 'الرصيد الوطني'],
    outcomes: [
      'يستطيع الإقليم ب إرسال وحدتين إلى الإقليم أ. يلبّي كلاهما حاجته ولا تبقى معدات فائضة على مستوى الدولة.',
      'ينقص كل إقليم وحدتان، ويبلغ العجز الوطني أربع وحدات. ونقل المعدات يغيّر موضع العجز بين الإقليمين.',
      'تغطّي أربع وحدات محفوظة في احتياطي منفصل العجز الكلّي. ويُستنفد الاحتياطي، فلا يبقى هامش وطني لهذا الاضطراب.',
    ],
    source: 'معاهدة الاتحاد الأوروبي، المادة ٥',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(civicLesson)) {
  locales[language].content ??= {};
  locales[language].content['civic-architecture'] = {overview, application, formal};
}

function createCivicFigure(language, depth) {
  const lesson = civicLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'civic-figure';
  if (depth === 'overview') {
    const table = make('table');
    const head = make('thead');
    const headers = make('tr');
    headers.append(...lesson.columns.map(name => Object.assign(make('th', name), {scope: 'col'})));
    head.append(headers);
    const body = make('tbody');
    pillarGlossary[language].forEach((pillar, index) => {
      const row = make('tr');
      row.append(Object.assign(make('th', pillar), {scope: 'row'}),
        ...lesson.rows[index].map(value => make('td', value)));
      body.append(row);
    });
    table.append(make('caption', lesson.caption), head, body);
    section.classList.add('pillar-matrix');
    section.tabIndex = 0;
    section.setAttribute('role', 'region');
    section.setAttribute('aria-label', lesson.caption);
    section.append(table);
  } else if (depth === 'application') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.choiceLabel);
    const select = make('select');
    lesson.choices.forEach((name, index) => select.append(new Option(name, String(index))));
    label.append(select);
    const result = make('div');
    result.setAttribute('aria-live', 'polite');
    result.setAttribute('aria-atomic', 'true');
    const balance = make('div');
    balance.className = 'civic-balance';
    const outcome = make('div');
    const format = new Intl.NumberFormat(language).format;
    function showScenario() {
      const index = select.selectedIndex;
      const {needs, reserve} = civicScenarios[index];
      const nationalBalance = 20 + reserve - needs[0] - needs[1];
      balance.replaceChildren();
      [needs[0], needs[1], reserve, nationalBalance].forEach((value, position) => {
        if (position) balance.append(' · ');
        balance.append(lesson.demandLabels[position] + ' ', make('bdi', format(value)));
      });
      outcome.textContent = lesson.outcomes[index];
    }
    select.addEventListener('change', showScenario);
    showScenario();
    result.append(balance, outcome);
    section.append(label, result);
  } else {
    const citation = make('p');
    citation.append(link(lesson.source, 'https://eur-lex.europa.eu/eli/treaty/teu_2016/art_5/oj/eng'));
    section.append(citation);
  }
  return section;
}
