const humanLesson = {
  en: {
    overview: [
      'You take the first step up a flight of stairs. The leg muscles begin doing more work, so their energy demand rises. As you climb, blood flow and breathing adjust to help deliver more oxygen and carry away carbon dioxide.',
      'That response belongs to the connected whole. Neural signals help activate muscles and adjust breathing and heart activity. Working muscles send feedback, and local changes in blood vessels help direct flow. Each subsystem does its own job. Coordination comes from those jobs fitting together in time.',
      'The bean seedling showed how distinct organs depend on one another’s outputs. The stairs add a question: how quickly must those outputs change when demand rises?',
    ],
    application: [
      'Picture the first few steps, when the interfaces have to adjust. In each case, ask what the muscles need, what they receive, and how long they can tolerate the difference.',
    ],
    formal: [
      'Every subsystem in the diagram has its own six pillars. To see how the boundary works, take circulation alone. Its Capacity includes the heart, blood, and vessels. Gas exchange and the muscles’ use of oxygen belong to the descriptions of those subsystems.',
      'The lung interface specifies the condition and flow of blood returning from gas exchange. The muscle interface specifies how much oxygenated blood must arrive and how soon. Changes inside the lungs can be described separately if those exchanges still meet the contract.',
      'At the muscle interface, oxygen delivery per unit time equals blood flow multiplied by the oxygen content of the incoming blood. A measurement that meets the requirement at rest says little about how fast delivery can rise. Circulation’s Margin includes spare delivery capacity. The muscles’ own energy reserves give them Margin to bridge a brief gap.',
    ],
    phaseLabel: 'Stage of the climb',
    phases: ['Standing still', 'First few steps', 'Continuing the climb'],
    boundary: 'One person · Four interacting subsystems',
    air: 'Across the body boundary · Air enters. Exhaled air carries carbon dioxide away.',
    names: ['Neural control', 'Leg muscles', 'Circulation', 'Breathing and gas exchange'],
    states: [
      ['Maintains posture and ongoing regulation.', 'Demand is at its standing level.', 'Delivers blood for the current demand.', 'Exchanges gases for the current demand.'],
      ['Signals activate the leg muscles and help adjust heart activity and breathing.', 'Contractions raise demand. Local energy reserves can bridge a brief gap.', 'Heart activity and local blood vessels begin adjusting delivery.', 'Ventilation starts adjusting as exertion changes.'],
      ['Movement signals and sensory feedback continue.', 'Working muscles keep using oxygen and releasing carbon dioxide.', 'Blood carries oxygen to the legs and returns with carbon dioxide.', 'Gas exchange adds oxygen to the blood and removes carbon dioxide.'],
    ],
    exchanges: [
      'Neural control and muscles exchange activation signals and sensory feedback.',
      'Circulation connects gas exchange with working muscles. It carries oxygen toward the muscles and carbon dioxide back toward the lungs.',
    ],
    trials: [
      ['The pumps, vessels, lungs, and muscles still work, but oxygen delivery rises more slowly than demand', 'Start at the circulation–muscle interface. A brief shortfall can be covered by local energy reserves and other pathways. A sustained shortfall can limit how much work the muscles can do.'],
      ['The blood arriving from the lungs carries enough oxygen per liter, but the legs still receive too little oxygen per minute', 'Check how much blood reaches the legs per minute. Oxygen content and blood flow both determine delivery at the interface.'],
    ],
    pillars: [
      'Heart, blood, and vessels provide the means to move blood.',
      'Sensed conditions such as pressure provide information relevant to maintaining flow.',
      'Blood follows vascular routes to and from exchange interfaces.',
      'Adjustments to heart activity and vessel diameter change how much blood flows and where it goes.',
      'Pumping blood takes energy.',
      'Spare delivery capacity gives circulation room to meet a rise in demand.',
    ],
    source: 'Human study of blood flow at the start of exercise',
  },
  es: {
    overview: [
      'Das el primer paso en una escalera. Los músculos de las piernas empiezan a trabajar más y aumenta su demanda de energía. Mientras subes, el flujo sanguíneo y la respiración se ajustan para llevar más oxígeno y retirar dióxido de carbono.',
      'Esa respuesta es del conjunto conectado. Las señales nerviosas ayudan a activar los músculos y a ajustar la respiración y la actividad del corazón. Los músculos activos envían información de vuelta, y los cambios locales de los vasos ayudan a dirigir el flujo. Cada subsistema cumple su función. La coordinación surge al encajar esas funciones en el tiempo.',
      'La plántula mostró cómo órganos distintos dependen de lo que entregan los demás. La escalera añade una pregunta: ¿con qué rapidez deben cambiar esas entregas cuando aumenta la demanda?',
    ],
    application: [
      'Imagina los primeros pasos, cuando las interfaces tienen que ajustarse. En cada caso, pregunta qué necesitan los músculos, qué reciben y cuánto tiempo pueden tolerar la diferencia.',
    ],
    formal: [
      'Cada subsistema del diagrama tiene sus propios seis pilares. Para ver cómo funciona el límite, considera la circulación. Su Capacidad incluye el corazón, la sangre y los vasos. El intercambio de gases y el uso de oxígeno por los músculos se describen dentro de sus respectivos subsistemas.',
      'La interfaz pulmonar especifica el estado y el flujo de la sangre que vuelve del intercambio gaseoso. La interfaz muscular especifica cuánta sangre oxigenada debe llegar y en cuánto tiempo. Los cambios internos de los pulmones pueden describirse por separado si los intercambios siguen cumpliendo los requisitos.',
      'En la interfaz muscular, la entrega de oxígeno por unidad de tiempo es el flujo sanguíneo multiplicado por el contenido de oxígeno de la sangre entrante. Una medición suficiente en reposo dice poco sobre la rapidez con que puede aumentar la entrega. La capacidad adicional de entrega es parte del Margen de la circulación. Las reservas propias de los músculos les dan Margen para cubrir un déficit breve.',
    ],
    phaseLabel: 'Etapa de la subida',
    phases: ['De pie', 'Primeros pasos', 'Durante la subida'],
    boundary: 'Una persona · Cuatro subsistemas conectados',
    air: 'En el límite del cuerpo · Entra aire. El aire espirado se lleva dióxido de carbono.',
    names: ['Control nervioso', 'Músculos de las piernas', 'Circulación', 'Respiración e intercambio de gases'],
    states: [
      ['Mantiene la postura y la regulación habitual.', 'La demanda corresponde a estar de pie.', 'Lleva sangre para cubrir la demanda actual.', 'Intercambia gases para cubrir la demanda actual.'],
      ['Las señales activan los músculos y ayudan a ajustar el corazón y la respiración.', 'Las contracciones aumentan la demanda. Las reservas locales pueden cubrir un déficit breve.', 'El corazón y los vasos locales empiezan a ajustar la entrega.', 'La ventilación empieza a ajustarse al esfuerzo.'],
      ['Continúan las señales de movimiento y la retroalimentación sensorial.', 'Los músculos siguen usando oxígeno y liberando dióxido de carbono.', 'La sangre lleva oxígeno a las piernas y regresa con dióxido de carbono.', 'El intercambio gaseoso incorpora oxígeno a la sangre y retira dióxido de carbono.'],
    ],
    exchanges: [
      'El control nervioso y los músculos intercambian señales de activación e información sensorial.',
      'La circulación conecta el intercambio gaseoso con los músculos activos. Lleva oxígeno a los músculos y devuelve dióxido de carbono hacia los pulmones.',
    ],
    trials: [
      ['Los subsistemas siguen funcionando, pero la entrega de oxígeno aumenta más despacio que la demanda', 'Empieza por la interfaz entre la circulación y el músculo. Las reservas locales y otras vías de suministro de energía pueden cubrir un déficit breve. Un déficit prolongado puede limitar el trabajo muscular.'],
      ['La sangre que viene de los pulmones lleva suficiente oxígeno por litro, pero las piernas reciben demasiado poco por minuto', 'Comprueba cuánta sangre llega a las piernas por minuto. Tanto su contenido de oxígeno como el flujo determinan la entrega en la interfaz.'],
    ],
    pillars: [
      'El corazón, la sangre y los vasos proporcionan los medios para mover la sangre.',
      'Las condiciones detectadas, como la presión, aportan información necesaria para mantener el flujo.',
      'La sangre sigue rutas vasculares hacia las interfaces de intercambio y desde ellas.',
      'Los ajustes del corazón y del diámetro de los vasos cambian cuánto flujo hay y hacia dónde va.',
      'Bombear sangre requiere energía.',
      'La capacidad adicional de entrega permite responder al aumento de la demanda.',
    ],
    source: 'Estudio del flujo sanguíneo al inicio del ejercicio en personas',
  },
  ar: {
    overview: [
      'تخطو أولى خطواتك على الدرج. تبدأ عضلات الساقين ببذل جهد أكبر فتزداد حاجتها إلى الطاقة. وأثناء الصعود يتكيّف تدفّق الدم والتنفس للمساعدة في إيصال مزيد من الأكسجين والتخلّص من ثاني أكسيد الكربون.',
      'هذه الاستجابة من عمل الكل المترابط. تساعد الإشارات العصبية على تنشيط العضلات وضبط التنفس ونشاط القلب. وترسل العضلات العاملة معلومات راجعة، وتساعد التغيّرات المحلية في الأوعية على توجيه الدم. يؤدي كل نظام فرعي عمله، وينشأ التنسيق من توافق هذه الأعمال في الوقت المناسب.',
      'بيّنت الشتلة كيف تعتمد الأعضاء المختلفة على ما تقدّمه لبعضها. ويضيف صعود الدرج سؤالًا: ما سرعة تغيّر هذه المخرجات حين يرتفع الطلب؟',
    ],
    application: [
      'تخيّل الخطوات الأولى حين تبدأ الواجهات في التكيّف. اسأل في كل حالة عمّا تحتاج إليه العضلات، وما يصل إليها، وكم يمكنها تحمّل الفارق.',
    ],
    formal: [
      'لكل نظام فرعي في الرسم ركائزه الست. لفهم أثر الحدود، انظر إلى الدورة الدموية وحدها. تشمل سعتها القلب والدم والأوعية. أما تبادل الغازات واستخدام العضلات للأكسجين فيندرجان في وصف نظاميهما الفرعيين.',
      'تحدّد واجهة الرئتين حالة الدم العائد من تبادل الغازات ومعدل تدفّقه. وتحدّد واجهة العضلات مقدار الدم المؤكسج الذي يجب أن يصل والوقت المتاح لوصوله. ويمكن وصف التغيّرات داخل الرئتين على حدة ما دامت التبادلات تستوفي متطلبات الواجهة.',
      'عند واجهة العضلات، يساوي الأكسجين الواصل في وحدة الزمن حاصل ضرب تدفّق الدم في محتواه من الأكسجين. قد يكفي الإمداد عند الوقوف مع بقاء سرعة زيادته مجهولة. وتشمل حصة الهامش في الدورة الدموية سعة الإمداد الاحتياطية. وتمنح احتياطيات الطاقة الخاصة بالعضلات هامشًا لتغطية نقص قصير.',
    ],
    phaseLabel: 'مرحلة الصعود',
    phases: ['الوقوف', 'الخطوات الأولى', 'مواصلة الصعود'],
    boundary: 'شخص واحد · أربعة أنظمة فرعية مترابطة',
    air: 'عند حدود الجسم · يدخل الهواء، ويحمل هواء الزفير ثاني أكسيد الكربون إلى الخارج.',
    names: ['التحكّم العصبي', 'عضلات الساقين', 'الدورة الدموية', 'التنفّس وتبادل الغازات'],
    states: [
      ['يحافظ على وضعية الجسم والتنظيم المعتاد.', 'الطلب عند مستوى الوقوف.', 'توصّل الدم بما يلائم الطلب الحالي.', 'يُبادَل الغاز بما يلائم الطلب الحالي.'],
      ['تنشّط الإشارات عضلات الساقين وتساعد في ضبط نشاط القلب والتنفس.', 'تزيد الانقباضات الطلب. وقد تغطّي الاحتياطيات المحلية نقصًا قصيرًا.', 'يبدأ القلب والأوعية المحلية في تعديل الإمداد.', 'تبدأ التهوية في التكيّف مع تغيّر المجهود.'],
      ['تستمر إشارات الحركة والتغذية الراجعة الحسّية.', 'تواصل العضلات استهلاك الأكسجين وإطلاق ثاني أكسيد الكربون.', 'يحمل الدم الأكسجين إلى الساقين ويعود بثاني أكسيد الكربون.', 'يضيف تبادل الغازات الأكسجين إلى الدم ويزيل ثاني أكسيد الكربون.'],
    ],
    exchanges: [
      'يتبادل التحكّم العصبي والعضلات إشارات التنشيط والمعلومات الحسّية الراجعة.',
      'تصل الدورة الدموية بين تبادل الغازات والعضلات العاملة، فتحمل الأكسجين نحو العضلات وثاني أكسيد الكربون نحو الرئتين.',
    ],
    trials: [
      ['تظلّ الأنظمة تعمل، لكن إمداد الأكسجين يرتفع أبطأ من الطلب', 'ابدأ من الواجهة بين الدورة الدموية والعضلات. قد تغطّي الاحتياطيات المحلية ومسارات أخرى لتوليد الطاقة نقصًا قصيرًا. وقد يحدّ النقص المستمر من قدرة العضلات على العمل.'],
      ['يحمل الدم القادم من الرئتين أكسجينًا كافيًا في كل لتر، لكن ما يصل إلى الساقين في الدقيقة قليل', 'تحقّق من كمية الدم التي تصل إلى الساقين في الدقيقة. يحدّد كلّ من محتوى الأكسجين وتدفّق الدم مقدار الإمداد عند الواجهة.'],
    ],
    pillars: [
      'يوفّر القلب والدم والأوعية الوسائل اللازمة لتحريك الدم.',
      'توفّر الإشارات المقاسة، مثل الضغط، معلومات لازمة للحفاظ على التدفّق.',
      'يسلك الدم مسارات وعائية من واجهات التبادل وإليها.',
      'يغيّر ضبط نشاط القلب وقطر الأوعية مقدار تدفّق الدم ووجهته.',
      'يتطلّب ضخّ الدم طاقة.',
      'تمنح سعة الإمداد الاحتياطية الدورة الدموية مجالًا لتلبية زيادة الطلب.',
    ],
    source: 'دراسة لتدفّق الدم لدى البشر في بداية المجهود',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(humanLesson)) {
  locales[language].content ??= {};
  locales[language].content.human = {overview, application, formal};
}

function createHumanFigure(language, depth) {
  const lesson = humanLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'human-figure';
  if (depth === 'overview') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.phaseLabel);
    const select = make('select');
    lesson.phases.forEach((phase, index) => select.append(new Option(phase, String(index))));
    label.append(select);
    const boundary = make('div');
    boundary.className = 'human-boundary';
    const subsystems = make('div');
    subsystems.className = 'human-subsystems';
    subsystems.setAttribute('aria-live', 'polite');
    const descriptions = lesson.names.map(name => {
      const subsystem = make('div');
      const description = make('span');
      subsystem.append(make('strong', name), description);
      subsystems.append(subsystem);
      return description;
    });
    const exchanges = make('ul');
    exchanges.className = 'human-exchanges';
    exchanges.append(...lesson.exchanges.map(exchange => make('li', exchange)));
    function showPhase() {
      descriptions.forEach((description, index) => {
        description.textContent = lesson.states[select.selectedIndex][index];
      });
    }
    select.addEventListener('change', showPhase);
    showPhase();
    boundary.append(make('strong', lesson.boundary), subsystems, exchanges);
    section.append(label, make('div', lesson.air), boundary);
  } else if (depth === 'application') {
    for (const [prompt, answer] of lesson.trials) {
      const details = make('details');
      details.append(make('summary', prompt), make('p', answer));
      section.append(details);
    }
  } else {
    const pillars = make('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(make('dt', pillar), make('dd', lesson.pillars[index])));
    const citation = make('p');
    citation.append(link(lesson.source, 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11467020/'));
    section.append(pillars, citation);
  }
  return section;
}
