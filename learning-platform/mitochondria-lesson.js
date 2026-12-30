const mitochondriaLesson = {
  en: {
    overview: [
      'A cell needs a steady supply of ATP to do its work. Individual mitochondria can wear out or become impaired while the cell still needs power. The cell can maintain its ATP supply through turnover if enough working capacity remains available during maintenance.',
      'One route for removing impaired mitochondria is mitophagy, a form of cellular recycling. In an experimentally studied route, Parkin helps mark impaired mitochondria for removal. Selected cargo is enclosed and delivered to a lysosome for breakdown. The cell still has to cover its ATP demand while this work goes on.',
      'Kate Meyer’s Three Biological Systems That Influence Aging and Longevity inspired this reading of the process through the six pillars.',
    ],
    application: [
      'You’re following one maintenance interval in a simplified cell. Start with six units of impaired cargo and add two more during the interval. Try clearing five units with slow renewal, then keep clearance the same and increase renewal. Watch both the cargo still waiting and the ATP supply.',
      'The exercise assumes that the selected cargo still contributes some ATP before removal. Faster clearance reduces the backlog. Whether it also leaves enough ATP for the cell’s work depends on how much usable output remains and how quickly renewal restores it.',
    ],
    formal: [
      'Let B be the backlog of impaired cargo at the beginning of a maintenance interval, A new arrivals, and R the amount removed. The next backlog is B′ = B + A − R, with R bounded by both available cargo and processing Capacity. Under sustained workload, average removal must at least match average arrivals to prevent the backlog from growing.',
      'At the ATP delivery interface, let S be supply, D demand, Y supply regained through renewal, and L the usable output lost during removal. In the exercise, S′ = S + Y − L and ATP supply Margin is M = S′ − D. The cell meets demand at this checkpoint when M ≥ 0. The exercise assumes one unit of usable ATP supply is lost per cargo unit removed, so L = R in the chosen units. Both the exercise rates and that conversion are illustrative.',
      'The exercise starts with 12 units of ATP supply against demand of 10. Spare processing Capacity is room to clear more cargo in a given interval. ATP supply Margin is room between output and demand. They can move in different directions. Persistence over the entire interval would require adequate supply throughout, including between checkpoints.',
      'The Parkin route is one example of selective removal. A mouse study also observed basal mitophagy in several tissues without PINK1, a protein associated with the studied Parkin route. The accounting model does not depend on a particular tagging pathway.',
    ],
    caption: 'From impaired mitochondrion to recycled cargo',
    pillars: [
      'Cellular machinery encloses mitochondrial cargo and breaks it down.',
      'Molecular tags identify cargo selected for removal.',
      'Enclosed cargo is handed off to a lysosome for breakdown.',
      'Damage-sensitive signals govern which cargo is selected.',
      'Tagging, enclosure, transport, and breakdown use cellular resources and time.',
      'Spare processing Capacity handles spikes in cargo. At the cell level, spare ATP supply gives the cell room to take some machinery out of service.',
    ],
    handoff: 'The removal pathway receives impaired mitochondrial cargo and breaks it down. At a separate interface, the cell’s energy machinery must keep delivering ATP for cell work.',
    clearance: 'Clearance during the interval',
    clearanceOptions: ['2 cargo units', '5 cargo units'],
    renewal: 'ATP supply regained through renewal',
    renewalOptions: ['2 supply units', '5 supply units'],
    metrics: ['Impaired cargo still waiting', 'ATP supply at the checkpoint', 'ATP demand'],
    pass: 'ATP supply meets demand.',
    fail: 'ATP supply falls short of demand.',
    parkin: 'Narendra et al. · Original Parkin study',
    basal: 'McWilliams et al. · Basal mitophagy in mouse tissues',
  },
  es: {
    overview: [
      'Una célula necesita un suministro continuo de ATP para funcionar. Algunas mitocondrias se deterioran mientras la célula sigue necesitando energía. La célula puede mantener su suministro mediante el recambio si conserva suficiente capacidad operativa durante el mantenimiento.',
      'Una vía para retirar mitocondrias deterioradas es la mitofagia, una forma de reciclaje celular. En una vía estudiada experimentalmente, la proteína Parkin ayuda a marcar las mitocondrias deterioradas para su retirada. El material seleccionado se envuelve y se entrega a un lisosoma para su degradación. Mientras tanto, la célula debe seguir cubriendo su demanda de ATP.',
      'El texto de Kate Meyer Three Biological Systems That Influence Aging and Longevity inspiró esta lectura del proceso a través de los seis pilares.',
    ],
    application: [
      'Observa un intervalo de mantenimiento en una célula simplificada. Empieza con seis unidades de material deteriorado y añade dos durante el intervalo. Prueba a retirar cinco unidades con una renovación lenta y luego aumenta la renovación sin cambiar la retirada. Observa tanto el material pendiente como el suministro de ATP.',
      'El ejercicio supone que el material seleccionado todavía aporta algo de ATP antes de retirarse. Una retirada más rápida reduce la acumulación. Que quede ATP suficiente para el trabajo celular depende de cuánto aporte usable permanezca y de la rapidez con que la renovación lo restablezca.',
    ],
    formal: [
      'Sea B el material deteriorado pendiente al comenzar el intervalo de mantenimiento, A el material que llega y R el que se retira. Al final queda B′ = B + A − R. Tanto el material disponible como la Capacidad de procesamiento limitan R. Con una carga sostenida, la retirada media debe igualar al menos las llegadas medias para evitar que se acumule material.',
      'En la interfaz de suministro de ATP, sean S el suministro, D la demanda, Y el suministro recuperado por renovación y L el aporte utilizable perdido durante la retirada. En el ejercicio, S′ = S + Y − L y el Margen de suministro es M = S′ − D. La célula cubre la demanda en este punto cuando M ≥ 0. Por cada unidad de material retirada se pierde una unidad de suministro utilizable, de modo que L = R en las unidades elegidas. Las tasas y esa conversión son ilustrativas.',
      'El ejercicio parte de 12 unidades de suministro de ATP frente a una demanda de 10. La Capacidad de procesamiento sobrante permite retirar más material por intervalo. El Margen de ATP es la diferencia entre el suministro y la demanda. Ambos pueden variar en sentidos distintos. Persistir durante todo el intervalo exigiría un suministro suficiente en todo momento, incluso entre puntos de control.',
      'La vía de Parkin es un ejemplo de retirada selectiva. Un estudio en ratones también observó mitofagia basal en varios tejidos sin PINK1, una proteína asociada con la vía de Parkin estudiada. El balance no depende de una vía concreta de marcado.',
    ],
    caption: 'De mitocondria deteriorada a material reciclado',
    pillars: [
      'La maquinaria celular envuelve y degrada el material mitocondrial.',
      'Las marcas moleculares identifican el material seleccionado para su retirada.',
      'El material envuelto se entrega a un lisosoma para su degradación.',
      'Las señales sensibles al daño regulan qué material se selecciona.',
      'Marcar, envolver, transportar y degradar requiere recursos celulares y tiempo.',
      'La Capacidad de procesamiento sobrante absorbe aumentos de carga. En la célula, el suministro de ATP sobrante permite retirar parte de la maquinaria.',
    ],
    handoff: 'La vía de retirada recibe y degrada material mitocondrial deteriorado. En otra interfaz, la maquinaria energética sigue suministrando ATP para el trabajo celular.',
    clearance: 'Retirada durante el intervalo',
    clearanceOptions: ['2 unidades de material', '5 unidades de material'],
    renewal: 'Suministro de ATP recuperado por renovación',
    renewalOptions: ['2 unidades de suministro', '5 unidades de suministro'],
    metrics: ['Material deteriorado pendiente', 'Suministro de ATP en el punto de control', 'Demanda de ATP'],
    pass: 'El suministro de ATP cubre la demanda.',
    fail: 'El suministro de ATP queda por debajo de la demanda.',
    parkin: 'Narendra et al. · Estudio original sobre Parkin',
    basal: 'McWilliams et al. · Mitofagia basal en tejidos de ratón',
  },
  ar: {
    overview: [
      'تحتاج الخلية إلى إمداد مستمرّ من الأدينوسين ثلاثي الفوسفات (ATP) لأداء أعمالها. وقد تتدهور بعض الميتوكوندريا فيما يستمرّ احتياج الخلية إلى الطاقة. ويمكن للخلية أن تحافظ على الإمداد عبر الاستبدال ما دامت لديها قدرة تشغيلية كافية أثناء الصيانة.',
      'أحد مسارات إزالة الميتوكوندريا المتضرّرة هو الالتهام الذاتي الانتقائي للميتوكوندريا، وهو شكل من أشكال إعادة التدوير الخلوي. في مسار دُرس تجريبيًّا، يساهم بروتين باركين في وسم الميتوكوندريا المتضرّرة تمهيدًا لإزالتها. تُحاط الحمولة المختارة وتُنقل إلى الجسيم الحالّ لتفكيكها. وخلال ذلك تظلّ الخلية بحاجة إلى تلبية طلبها على ATP.',
      'استلهمنا قراءة هذه العملية بالركائز الستّ من مقال كيت ماير عن ثلاثة أنظمة بيولوجية تؤثّر في الشيخوخة وطول العمر.',
    ],
    application: [
      'تابع فترة صيانة واحدة في خلية مبسّطة. تبدأ الفترة بستّ وحدات من الحمولة المتضرّرة وتضاف وحدتان خلالها. جرّب إزالة خمس وحدات مع تجديد بطيء، ثم زِد التجديد مع إبقاء الإزالة كما هي. راقب الحمولة المتبقّية وإمداد ATP.',
      'يفترض التمرين أنّ الحمولة المختارة ما زالت تسهم في إمداد ATP قبل إزالتها. تقليص الحمولة المتراكمة أسرع عند زيادة الإزالة. أمّا كفاية ATP لعمل الخلية فتعتمد على الإمداد المتبقّي وسرعة تجدّده.',
    ],
    formal: [
      'ليكن B مقدار الحمولة المتضرّرة المتراكمة عند بدء فترة الصيانة، وA الحمولة الجديدة، وR ما يُزال. يصبح المتبقّي \u2066B′ = B + A − R\u2069. وتحدّ الحمولة المتاحة والسعة التشغيلية من R. ولمنع تراكم الحمولة تحت عبء مستمرّ، ينبغي أن يساوي متوسّط الإزالة على الأقلّ متوسّط الحمولة الجديدة.',
      'عند واجهة إمداد ATP، ليكن S الإمداد وD الطلب وY الإمداد المستعاد بالتجديد وL ما يُفقد من الإمداد المتاح أثناء الإزالة. في التمرين \u2066S′ = S + Y − L\u2069، وهامش الإمداد \u2066M = S′ − D\u2069. يُلبّى الطلب عند نقطة القياس إذا كان \u2066M ≥ 0\u2069. ويفترض التمرين فقدان وحدة من الإمداد المتاح مقابل كلّ وحدة حمولة تُزال، أي \u2066L = R\u2069 بالوحدات المختارة. المعدّلات وهذا التحويل للتوضيح.',
      'يبدأ التمرين بإمداد يعادل ١٢ وحدة من ATP مقابل طلب يعادل ١٠ وحدات. وتتيح السعة التشغيلية الفائضة إزالة حمولة أكبر في الفترة نفسها. وهامش ATP هو الفرق بين الإمداد والطلب. ويمكن أن يتغيّرا في اتّجاهين مختلفين. ويتطلّب الاستمرار أن يكفي الإمداد طوال الفترة، بما في ذلك بين نقاط القياس.',
      'مسار باركين مثال على الإزالة الانتقائية. ورصدت دراسة على الفئران الالتهام الذاتي القاعدي للميتوكوندريا في عدّة أنسجة في غياب PINK1، وهو بروتين يرتبط بمسار باركين المدروس. ويمكن تطبيق الحساب بصرف النظر عن مسار الوسم.',
    ],
    caption: 'من ميتوكوندريا متضرّرة إلى حمولة قابلة لإعادة التدوير',
    pillars: [
      'تحيط الآليات الخلوية بحمولة الميتوكوندريا وتفكّكها.',
      'تحدّد العلامات الجزيئية الحمولة المختارة للإزالة.',
      'تُنقل الحمولة المحاطة إلى الجسيم الحالّ لتفكيكها.',
      'تضبط الإشارات الحسّاسة للضرر اختيار الحمولة.',
      'يستهلك الوسم والإحاطة والنقل والتفكيك موارد خلوية ووقتًا.',
      'تمتصّ السعة التشغيلية الفائضة الزيادات المؤقّتة في الحمولة. ويتيح فائض إمداد ATP للخلية إخراج بعض الآليات من الخدمة.',
    ],
    handoff: 'يستقبل مسار الإزالة حمولة الميتوكوندريا المتضرّرة ويفكّكها. وعند واجهة أخرى، تواصل آليات إنتاج الطاقة توفير ATP لعمل الخلية.',
    clearance: 'الحمولة المزالة خلال الفترة',
    clearanceOptions: ['وحدتان من الحمولة', '٥ وحدات من الحمولة'],
    renewal: 'إمداد ATP المستعاد بالتجديد',
    renewalOptions: ['وحدتان من الإمداد', '٥ وحدات من الإمداد'],
    metrics: ['الحمولة المتضرّرة المتبقّية', 'إمداد ATP عند نقطة القياس', 'الطلب على ATP'],
    pass: 'يلبّي إمداد ATP الطلب.',
    fail: 'إمداد ATP دون الطلب.',
    parkin: 'ناريندرا وزملاؤه · الدراسة الأصلية لبروتين باركين',
    basal: 'ماك ويليامز وزملاؤه · الالتهام الذاتي القاعدي للميتوكوندريا في أنسجة الفئران',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(mitochondriaLesson)) {
  locales[language].content ??= {};
  locales[language].content.mitochondria = {overview, application, formal};
}

function createMitochondriaFigure(language, depth) {
  const lesson = mitochondriaLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  const citation = make('p');

  if (depth === 'overview') {
    const figure = make('figure');
    figure.className = 'lesson-loop-figure';
    const pathway = make('dl');
    pathway.className = 'lesson-loop';
    const support = make('dl');
    support.className = 'lesson-loop-support';
    for (const index of [3, 1, 2, 0, 4, 5]) {
      const card = make('div');
      card.append(make('dt', pillarGlossary[language][index]), make('dd', lesson.pillars[index]));
      (index < 4 ? pathway : support).append(card);
    }
    const handoff = make('p', lesson.handoff);
    handoff.className = 'lesson-loop-feedback';
    figure.append(make('figcaption', lesson.caption), pathway, handoff, support);
    citation.append(link(lesson.parkin, 'https://pubmed.ncbi.nlm.nih.gov/19029340/'));
    section.append(figure, citation);
    return section;
  }

  if (depth === 'formal') {
    citation.append(link(lesson.basal, 'https://pubmed.ncbi.nlm.nih.gov/29337137/'));
    return citation;
  }

  section.className = 'lesson-comparison';
  const format = new Intl.NumberFormat(language).format;
  const [clearance, renewal] = [[lesson.clearance, lesson.clearanceOptions], [lesson.renewal, lesson.renewalOptions]].map(([text, options]) => {
    const label = make('label', text);
    const select = make('select');
    [2, 5].forEach((value, index) => select.append(new Option(options[index], String(value))));
    label.append(select);
    section.append(label);
    return select;
  });
  const summary = make('div');
  summary.setAttribute('aria-live', 'polite');
  summary.setAttribute('aria-atomic', 'true');
  const metrics = make('dl');
  metrics.className = 'lesson-loop-support';
  const values = lesson.metrics.map(text => {
    const card = make('div');
    const value = make('bdi');
    const cell = make('dd');
    cell.append(value);
    card.append(make('dt', text), cell);
    metrics.append(card);
    return value;
  });
  const outcome = make('strong');
  const initialSupply = 12;
  const demand = 10;
  const availableCargo = 6 + 2;
  values[2].textContent = format(demand);
  summary.append(metrics, outcome);
  section.append(summary);

  function update() {
    const removed = Number(clearance.value);
    const supply = initialSupply + Number(renewal.value) - removed;
    values[0].textContent = format(availableCargo - removed);
    values[1].textContent = format(supply);
    outcome.textContent = supply >= demand ? lesson.pass : lesson.fail;
  }

  clearance.addEventListener('change', update);
  renewal.addEventListener('change', update);
  update();
  return section;
}
