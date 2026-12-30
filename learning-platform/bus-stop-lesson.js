const busStopStages = [
  {bus: 0, map: 0},
  {bus: 1, map: 0},
  {bus: 1, map: 1},
];

const busStopLesson = {
  en: {
    overview: [
      'You reach the stop the trip planner shows. The sign agrees, so you wait. Your bus arrives on schedule across the intersection and leaves with empty seats. The city moved the stop, and the directions riders rely on still point to the old one.',
      'This hypothetical case isolates a Map failure. Dispatch has the new stop and the bus follows its instructions. Riders follow theirs, too. The two Maps disagree about where boarding happens, so the bus and its riders miss each other.',
    ],
    application: [
      'The agency wants riders to find and board the bus through the move. For each response, predict which riders can now reach the right place.',
    ],
    formal: [
      'Let S(t) be the stop actually served at time t, and Mᵢ(t) the stop shown to riders by channel i, such as a sign or trip planner. For the handoff to work through that channel, Mᵢ(t) must match S(t) for the trip in question. The rider needs the correct information soon enough to reach the stop and board.',
      'Records can be accurate for different times. A notice can say where the bus stops today and where it will stop from Monday onward. The Map carries both locations and the effective time. Protocol carries the update to all the places riders get directions. The Governor establishes when the change takes effect and can require those channels to be checked before the move.',
      'The persistence criterion is successful access to the service: riders can locate and board a bus at the advertised place and time. An on-time bus and spare seats describe pieces of the service. Boarding is the exchange that has to happen.',
    ],
    stageLabel: 'Stop and rider directions',
    stages: ['Before the move', 'Stop moves, directions stay put', 'Directions are corrected'],
    locations: ['Original corner', 'Across the intersection'],
    riders: 'Riders follow the trip planner and signs here.',
    bus: 'The bus stops here on schedule.',
    empty: 'Neither the bus nor its riders arrive here.',
    outcomes: ['Riders and bus meet. Boarding works.', 'Riders wait at the old stop while the bus serves the new one.', 'Riders and bus meet at the new stop. Boarding works with the same fleet.'],
    trials: [
      ['Add another bus that serves the new stop', 'Capacity increases. Riders who follow the old directions still wait across the intersection.'],
      ['Update the trip planner and leave the signs unchanged', 'Riders who use the current trip planner can find the new stop. Riders who rely on the signs still have the old Map.'],
      ['Post both locations in advance, with a clear date for the switch', 'Riders can use the original stop before the change and the new stop afterward. The effective date makes the directions useful on both sides of the switch.'],
    ],
    pillars: [
      'Buses, drivers, and seats available for the service.',
      'Dispatch records and rider directions show where and when buses stop.',
      'Dispatch instructions guide drivers. Notices, signs, and trip planners carry directions to riders.',
      'The agency approves the change and sets when the new stop takes effect. Dispatch keeps buses on the revised schedule.',
      'Each run takes fuel and driver time. Revising and checking directions takes work.',
      'Spare seats and time in the schedule absorb ordinary crowds and delays.',
    ],
  },
  es: {
    overview: [
      'Llegas a la parada que indica el planificador de viajes. El cartel coincide, así que esperas. Tu autobús llega a tiempo al otro lado del cruce y se va con asientos vacíos. La ciudad trasladó la parada, y las indicaciones para los pasajeros siguen apuntando a la anterior.',
      'Este caso hipotético aísla un fallo del Mapa. El centro de operaciones conoce la nueva parada y el autobús sigue sus instrucciones. Los pasajeros también siguen las suyas. Los dos Mapas discrepan sobre el lugar de embarque, de modo que el autobús y sus pasajeros no se encuentran.',
    ],
    application: [
      'La agencia quiere que los pasajeros encuentren y aborden el autobús durante el cambio. En cada caso, predice quién puede llegar ahora al lugar correcto.',
    ],
    formal: [
      'Sea S(t) la parada que se usa en el momento t y Mᵢ(t) la parada que muestra el canal i, como un cartel o un planificador. Para que funcione el encuentro a través de ese canal, Mᵢ(t) debe coincidir con S(t) para ese viaje. Los pasajeros necesitan la información correcta con tiempo para llegar y subir.',
      'Las indicaciones pueden ser correctas para fechas distintas. Un aviso puede decir dónde para el autobús hoy y dónde parará a partir del lunes. El Mapa incluye ambos lugares y la fecha de vigencia. El Protocolo transmite el cambio a todos los canales que usan los pasajeros. El Gobernador fija cuándo entra en vigor y puede exigir que se comprueben esos canales antes del traslado.',
      'El criterio de persistencia es el acceso efectivo al servicio: los pasajeros pueden encontrar y abordar el autobús en el lugar y la hora anunciados. La puntualidad y los asientos libres describen partes del servicio. Subir al autobús es el intercambio que debe ocurrir.',
    ],
    stageLabel: 'Parada e indicaciones',
    stages: ['Antes del traslado', 'Cambia la parada y siguen las indicaciones antiguas', 'Se corrigen las indicaciones'],
    locations: ['Esquina original', 'Al otro lado del cruce'],
    riders: 'Los pasajeros llegan aquí siguiendo el planificador y los carteles.',
    bus: 'El autobús para aquí a tiempo.',
    empty: 'Aquí no llegan ni el autobús ni sus pasajeros.',
    outcomes: ['El autobús y los pasajeros se encuentran. Pueden subir.', 'Los pasajeros esperan en la parada antigua y el autobús para en la nueva.', 'El autobús y los pasajeros se encuentran en la nueva parada. Pueden subir con la misma flota.'],
    trials: [
      ['Añadir otro autobús que use la parada nueva', 'Aumenta la Capacidad. Quienes siguen las indicaciones antiguas esperan al otro lado del cruce.'],
      ['Actualizar el planificador y dejar los carteles como están', 'Quienes usan el planificador actualizado pueden encontrar la parada nueva. Quienes dependen de los carteles conservan el Mapa antiguo.'],
      ['Anunciar antes ambos lugares y la fecha exacta del cambio', 'Los pasajeros pueden usar la parada original antes del cambio y la nueva después. La fecha de vigencia hace útiles las indicaciones en ambos períodos.'],
    ],
    pillars: [
      'Autobuses, conductores y asientos disponibles para el servicio.',
      'Los registros de operación y las indicaciones muestran dónde y cuándo paran los autobuses.',
      'Las instrucciones guían a los conductores. Los avisos, carteles y planificadores orientan a los pasajeros.',
      'La agencia aprueba el cambio y fija cuándo entra en vigor. El centro de operaciones mantiene el horario revisado.',
      'Cada recorrido consume combustible y tiempo del conductor. Revisar y comprobar las indicaciones requiere trabajo.',
      'Los asientos libres y el tiempo de reserva en el horario amortiguan aumentos de pasajeros y retrasos habituales.',
    ],
  },
  ar: {
    overview: [
      'تصل إلى الموقف الذي يعرضه مخطّط الرحلات. وتؤكّد اللافتة الموقع فتنتظر. تصل حافلتك في موعدها إلى الجهة الأخرى من التقاطع وتغادر وفيها مقاعد شاغرة. نقلت المدينة الموقف، وما زالت الإرشادات تدلّ الركّاب على الموقف القديم.',
      'تعزل هذه الحالة الافتراضية خللًا في الخريطة. يعرف مركز التشغيل الموقف الجديد، وتتّبع الحافلة تعليماته. ويتّبع الركّاب إرشاداتهم أيضًا. تختلف الخريطتان بشأن موقع الصعود، فلا تلتقي الحافلة بركّابها.',
    ],
    application: [
      'تريد هيئة النقل أن يجد الركّاب الحافلة ويصعدوا إليها خلال الانتقال. توقّع في كل حالة من يستطيع الوصول إلى المكان الصحيح.',
    ],
    formal: [
      'ليكن S(t) الموقف الذي تخدمه الحافلة في الوقت t، وMᵢ(t) الموقف الذي تعرضه القناة i، مثل لافتة أو مخطّط رحلات. لكي يتمكّن الركّاب من الصعود عبر تلك القناة، يجب أن يتطابق الموقعان للرحلة المعنيّة. ويحتاج الركّاب إلى المعلومة الصحيحة قبل وقت كافٍ للوصول والصعود.',
      'قد تصحّ الإرشادات لأوقات مختلفة. يمكن للإعلان أن يوضّح أين تتوقّف الحافلة اليوم وأين ستتوقّف اعتبارًا من الاثنين. وتحمل الخريطة الموقعين ووقت بدء العمل بالتغيير. وينقل البروتوكول التحديث إلى كلّ القنوات التي يستخدمها الركّاب. ويحدّد الضابط وقت سريان التغيير ويمكنه اشتراط فحص تلك القنوات قبله.',
      'معيار الاستمرار هو الوصول الفعلي إلى الخدمة: يستطيع الركّاب العثور على الحافلة والصعود في المكان والوقت المعلنين. وصول الحافلة في الموعد وتوفّر المقاعد جانبان من الخدمة. والصعود هو التبادل الذي يجب أن يتحقّق.',
    ],
    stageLabel: 'الموقف وإرشادات الركّاب',
    stages: ['قبل نقل الموقف', 'نُقل الموقف وبقيت الإرشادات القديمة', 'صُحّحت الإرشادات'],
    locations: ['الزاوية الأصلية', 'الجهة الأخرى من التقاطع'],
    riders: 'يصل الركّاب إلى هنا باتّباع مخطّط الرحلات واللافتات.',
    bus: 'تتوقّف الحافلة هنا في موعدها.',
    empty: 'لا تصل الحافلة ولا ركّابها إلى هنا.',
    outcomes: ['تلتقي الحافلة بالركّاب ويمكنهم الصعود.', 'ينتظر الركّاب في الموقف القديم بينما تخدم الحافلة الموقف الجديد.', 'تلتقي الحافلة بالركّاب في الموقف الجديد ويمكنهم الصعود باستخدام الأسطول نفسه.'],
    trials: [
      ['تُضاف حافلة تخدم الموقف الجديد', 'تزداد السعة، ويظلّ من يتّبع الإرشادات القديمة ينتظر في الجهة الأخرى من التقاطع.'],
      ['يُحدّث مخطّط الرحلات وتبقى اللافتات كما هي', 'يستطيع مستخدمو المخطّط المحدّث إيجاد الموقف الجديد. ويظلّ لدى من يعتمدون على اللافتات الخريطة القديمة.'],
      ['يُعلَن عن الموقعين مسبقًا مع تحديد موعد الانتقال', 'يستطيع الركّاب استخدام الموقف الأصلي قبل التغيير والجديد بعده. ويجعل تاريخ السريان الإرشادات مفيدة في الفترتين.'],
    ],
    pillars: [
      'الحافلات والسائقون والمقاعد المتاحة للخدمة.',
      'تبيّن سجلات التشغيل وإرشادات الركّاب أين تتوقّف الحافلات ومتى.',
      'توجّه تعليمات التشغيل السائقين. وتنقل الإعلانات واللافتات ومخطّطات الرحلات الإرشادات إلى الركّاب.',
      'توافق الهيئة على تغيير الموقف وتحدّد وقت سريانه. ويحافظ مركز التشغيل على الجدول المعدّل.',
      'تستهلك كلّ رحلة وقودًا ووقتًا من السائق. ويتطلّب تحديث الإرشادات وفحصها عملًا.',
      'تساعد المقاعد الشاغرة والوقت الاحتياطي في الجدول على استيعاب الازدحام والتأخير المعتادين.',
    ],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(busStopLesson)) {
  locales[language].content ??= {};
  locales[language].content['bus-stop'] = {overview, application, formal};
}

function createBusStopFigure(language, depth) {
  const lesson = busStopLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'bus-figure';
  if (depth === 'overview') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.stageLabel);
    const select = make('select');
    lesson.stages.forEach((name, index) => select.append(new Option(name, String(index))));
    label.append(select);
    const view = make('div');
    view.setAttribute('aria-live', 'polite');
    view.setAttribute('aria-atomic', 'true');
    function showStage() {
      const index = select.selectedIndex;
      const {bus, map} = busStopStages[index];
      const stops = make('div');
      stops.className = 'bus-stops';
      lesson.locations.forEach((location, stop) => {
        const card = make('div');
        card.className = 'bus-stop';
        const hasBus = bus === stop;
        const hasRiders = map === stop;
        if (hasBus && hasRiders) card.dataset.boarding = '';
        card.append(make('strong', location));
        if (hasBus) card.append(make('span', lesson.bus));
        if (hasRiders) card.append(make('span', lesson.riders));
        if (!hasBus && !hasRiders) card.append(make('span', lesson.empty));
        stops.append(card);
      });
      view.replaceChildren(stops, make('strong', lesson.outcomes[index]));
    }
    select.addEventListener('change', showStage);
    showStage();
    section.append(label, view);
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
    section.append(pillars);
  }
  return section;
}
