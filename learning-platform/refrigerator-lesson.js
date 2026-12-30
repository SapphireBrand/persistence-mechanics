const refrigeratorLesson = {
  en: {
    overview: [
      'Open a refrigerator and some warmth gets in. Put in warm groceries and they release heat as they cool. Even with the door shut, heat seeps through the cabinet. What persists is the cold storage the refrigerator provides as it repeatedly removes that heat.',
      'The compressor drives a refrigerant loop. An evaporator absorbs heat inside the cabinet, and a condenser releases heat into the room. The compressor starts when the measured temperature reaches the upper control threshold and stops when it falls to the lower one. The temperature can rise and fall within that band while the food stays cold.',
    ],
    application: [
      'The door is left ajar. The temperature reading is accurate, the thermostat calls for cooling, and the compressor runs. Compare two illustrative heat loads and predict what happens to the remaining Margin.',
      'After a brief opening, closing the door cuts the heat gain and lets the refrigerator recover. If the door stays ajar and heat keeps entering faster than the compressor can remove it, starting colder buys time. Reducing the incoming heat or increasing cooling Capacity changes which way the temperature moves.',
    ],
    formal: [
      'Model the cabinet and its contents as a single temperature T with effective thermal capacitance C. Let H be heat entering the modeled cold space, Q the cooling rate available when the compressor is running, and u ∈ {0, 1} its state. Both heat rates are in watts. The heat balance is C dT/dt = H − u Q.',
      'The Map is the sensor estimate T̂. The ideal on/off Governor sets u = 1 at or above its upper threshold Tₕ and u = 0 at or below its lower threshold Tₗ. Between those thresholds it holds the previous state. This dead band, called hysteresis, gives the compressor distinct start and stop points.',
      'For an upper storage limit Tₘₐₓ, instantaneous Margin is Tₘₐₓ − T. With an accurate sensor, the Margin when cooling starts is Tₘₐₓ − Tₕ. If the compressor stays on and the rates stay constant with H > Q, that remaining Margin is consumed in C(Tₘₐₓ − Tₕ)/(H − Q). If H < Q, cooling restores Margin.',
      'At constant compressor power P and with auxiliaries omitted, the electrical Toll over a time window equals P times the compressor’s run time. In steady operation the heat sent to the room is the heat extracted from the cold space plus the work supplied. The model uses a single temperature, so it cannot resolve separate air and food temperatures or predict food safety.',
    ],
    caption: 'The refrigerator’s feedback loop',
    pillars: [
      'The insulated cabinet slows warming. The compressor and coils move heat into the room.',
      'The sensor reading represents the temperature inside.',
      'The sensor sends its reading to the thermostat, which sends an on/off command to the compressor.',
      'The thermostat decides when to start and stop cooling.',
      'Electricity powers the compressor while it runs.',
      'The gap to the upper storage limit gives the cabinet room to warm.',
    ],
    feedback: 'Cooling changes the cabinet temperature, which the sensor reads again.',
    choice: 'Door condition',
    conditions: ['Door shut', 'Door left ajar'],
    rates: ['Heat entering the cabinet', 'Heat removed while running'],
    watts: 'W',
    outcomes: [
      'The cabinet cools and Margin grows. At the lower threshold, the thermostat stops the compressor.',
      'The cabinet warms and Margin shrinks even with the compressor running. If this continues, the cabinet crosses the upper storage limit.',
    ],
    source: 'U.S. Department of Energy · Residential refrigeration cycle (§3.3.1.1)',
  },
  es: {
    overview: [
      'Al abrir el refrigerador entra calor. Los alimentos recién comprados también ceden calor al enfriarse. Incluso con la puerta cerrada, el calor se filtra a través del gabinete. Lo que persiste es la conservación en frío que ofrece el refrigerador al extraer ese calor una y otra vez.',
      'El compresor impulsa un circuito de refrigerante. El evaporador absorbe calor dentro del gabinete y el condensador lo cede a la habitación. El compresor arranca cuando la temperatura medida alcanza el umbral superior y se detiene al bajar al inferior. Dentro de ese intervalo la temperatura puede subir y bajar mientras los alimentos se mantienen fríos.',
    ],
    application: [
      'La puerta queda entreabierta. La lectura de temperatura es correcta, el termostato pide enfriamiento y el compresor funciona. Compara dos cargas térmicas ilustrativas y predice qué le ocurre al Margen restante.',
      'Tras una apertura breve, cerrar la puerta reduce la entrada de calor y permite que el refrigerador se recupere. Si la puerta queda entreabierta y sigue entrando calor más rápido de lo que el compresor puede extraerlo, empezar a menor temperatura da más tiempo. Reducir el calor entrante o aumentar la Capacidad de enfriamiento cambia el sentido en el que evoluciona la temperatura.',
    ],
    formal: [
      'Representemos el gabinete y su contenido mediante una sola temperatura T y una capacidad térmica efectiva C. Sea H la tasa de entrada de calor al espacio frío, Q la tasa de extracción disponible con el compresor en marcha y u ∈ {0, 1} su estado. Ambas tasas se expresan en vatios. El balance térmico es C dT/dt = H − u Q.',
      'El Mapa es la estimación T̂ del sensor. El Gobernador ideal fija u = 1 al alcanzar o superar el umbral superior Tₕ y u = 0 al alcanzar o bajar del umbral inferior Tₗ. Entre ambos umbrales conserva el estado anterior. Esta banda de histéresis establece puntos distintos de arranque y parada.',
      'Si Tₘₐₓ es el límite superior de conservación, el Margen instantáneo es Tₘₐₓ − T. Con un sensor preciso, al comenzar el enfriamiento el Margen es Tₘₐₓ − Tₕ. Si el compresor sigue en marcha y las tasas son constantes con H > Q, el Margen se agota en C(Tₘₐₓ − Tₕ)/(H − Q). Si H < Q, el enfriamiento recupera Margen.',
      'Con una potencia constante P del compresor y omitiendo los equipos auxiliares, el Coste eléctrico durante un intervalo es P multiplicada por el tiempo de funcionamiento. En régimen estable, el calor transferido a la habitación es el calor extraído del espacio frío más el trabajo aportado. El modelo usa una sola temperatura, por lo que no distingue la del aire de la de los alimentos ni predice su seguridad.',
    ],
    caption: 'El bucle de control del refrigerador',
    pillars: [
      'El gabinete aislado retrasa el calentamiento. El compresor y los serpentines transfieren calor a la habitación.',
      'La lectura del sensor representa la temperatura interior.',
      'El sensor envía la lectura al termostato, que ordena al compresor arrancar o detenerse.',
      'El termostato decide cuándo empieza y termina el enfriamiento.',
      'La electricidad alimenta el compresor mientras está en marcha.',
      'La distancia hasta el límite superior deja margen para que suba la temperatura.',
    ],
    feedback: 'El enfriamiento cambia la temperatura del gabinete y el sensor vuelve a medirla.',
    choice: 'Estado de la puerta',
    conditions: ['Puerta cerrada', 'Puerta entreabierta'],
    rates: ['Calor que entra al gabinete', 'Calor extraído con el compresor en marcha'],
    watts: 'W',
    outcomes: [
      'El gabinete se enfría y el Margen crece. En el umbral inferior, el termostato detiene el compresor.',
      'El gabinete se calienta y el Margen disminuye aunque el compresor siga en marcha. Si esto continúa, la temperatura supera el límite superior.',
    ],
    source: 'Departamento de Energía de EE. UU. · Ciclo de refrigeración doméstica (§3.3.1.1)',
  },
  ar: {
    overview: [
      'عند فتح الثلاجة تدخل بعض الحرارة. وتطلق المشتريات الدافئة حرارة وهي تبرد. وحتى والباب مغلق تتسرّب الحرارة عبر جدران الحجرة. وما يستمر هو حفظ الطعام باردًا بفضل إخراج الثلاجة لهذه الحرارة مرارًا.',
      'يحرّك الضاغط مائع التبريد في دارة. يمتصّ المبخّر الحرارة داخل الحجرة، ويطرحها المكثّف في الغرفة. يبدأ الضاغط العمل عندما تبلغ الحرارة المقيسة العتبة العليا ويتوقّف عندما تهبط إلى العتبة الدنيا. يمكن للحرارة أن ترتفع وتنخفض ضمن هذا النطاق فيما يظلّ الطعام باردًا.',
    ],
    application: [
      'تُرك الباب مواربًا. قراءة الحرارة صحيحة ومنظّم الحرارة يطلب التبريد والضاغط يعمل. قارن بين حملين حراريين توضيحيين وتوقّع ما سيحدث للهامش المتبقّي.',
      'بعد فتح الباب لفترة وجيزة، يقلّل إغلاقه دخول الحرارة ويتيح للثلاجة التعافي. وإذا بقي مواربًا ودخلت الحرارة أسرع ممّا يستطيع الضاغط إخراجها، فإن البدء من درجة أقل يتيح وقتًا أطول. تقليل الحرارة الداخلة أو زيادة سعة التبريد يغيّر اتّجاه تغيّر درجة الحرارة.',
    ],
    formal: [
      'نمذّج الحجرة ومحتوياتها بدرجة حرارة واحدة T وسعة حرارية فعّالة C. يمثّل H معدّل دخول الحرارة إلى الحيّز البارد، ويمثّل Q معدّل سحبها أثناء عمل الضاغط، وتمثّل \u2066u ∈ {0, 1}\u2069 حالة الضاغط. يُقاس المعدّلان بالواط. معادلة الاتّزان الحراري هي \u2066C dT/dt = H − u Q\u2069.',
      'الخريطة هي تقدير المستشعر T̂. يضبط الضابط المثالي \u2066u = 1\u2069 عند بلوغ العتبة العليا Tₕ أو تجاوزها، ويضبط \u2066u = 0\u2069 عند بلوغ العتبة الدنيا Tₗ أو النزول عنها. وبين العتبتين يبقي على الحالة السابقة. وبهذا النطاق الفاصل، المعروف بالتباطؤ، تختلف نقطة تشغيل الضاغط عن نقطة إيقافه.',
      'عند تحديد الحدّ الأعلى للتخزين Tₘₐₓ، يكون الهامش الآني \u2066Tₘₐₓ − T\u2069. ومع مستشعر دقيق، يكون الهامش عند بدء التبريد \u2066Tₘₐₓ − Tₕ\u2069. إذا بقي الضاغط يعمل وثبت المعدّلان مع تحقّق \u2066H > Q\u2069، ينفد الهامش خلال \u2066C(Tₘₐₓ − Tₕ)/(H − Q)\u2069. وإذا تحقّق \u2066H < Q\u2069، يعيد التبريد بناء الهامش.',
      'إذا كانت قدرة الضاغط P ثابتة وأُهملت الأجهزة المساعدة، فالكلفة الكهربائية خلال فترة تساوي P مضروبة في زمن تشغيل الضاغط. في التشغيل المستقر، تساوي الحرارة المطروحة في الغرفة الحرارة المسحوبة من الحيّز البارد مضافًا إليها الشغل المبذول. يستخدم النموذج درجة حرارة واحدة، فلا يميّز حرارة الهواء من حرارة الطعام ولا يتنبّأ بسلامته.',
    ],
    caption: 'حلقة التغذية الراجعة في الثلاجة',
    pillars: [
      'تبطئ الحجرة المعزولة ارتفاع الحرارة. وينقل الضاغط والملفّان الحرارة إلى الغرفة.',
      'تمثّل قراءة المستشعر درجة الحرارة في الداخل.',
      'يرسل المستشعر القراءة إلى منظّم الحرارة، الذي يرسل أمر التشغيل أو الإيقاف إلى الضاغط.',
      'يقرّر منظّم الحرارة متى يبدأ التبريد ومتى يتوقّف.',
      'تغذّي الكهرباء الضاغط بالطاقة أثناء عمله.',
      'تتيح المسافة إلى الحدّ الأعلى للتخزين مجالًا لارتفاع الحرارة.',
    ],
    feedback: 'يغيّر التبريد درجة حرارة الحجرة، فيقيسها المستشعر من جديد.',
    choice: 'حالة الباب',
    conditions: ['الباب مغلق', 'الباب موارب'],
    rates: ['الحرارة الداخلة إلى الحجرة', 'الحرارة المسحوبة أثناء عمل الضاغط'],
    watts: 'واط',
    outcomes: [
      'تبرد الحجرة ويزداد الهامش. وعند العتبة الدنيا يوقف منظّم الحرارة الضاغط.',
      'ترتفع حرارة الحجرة ويضيق الهامش رغم استمرار عمل الضاغط. وإذا استمرّ ذلك، تتجاوز الحرارة الحدّ الأعلى للتخزين.',
    ],
    source: 'وزارة الطاقة الأمريكية · دورة التبريد المنزلية (§3.3.1.1)',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(refrigeratorLesson)) {
  locales[language].content ??= {};
  locales[language].content.refrigerator = {overview, application, formal};
}

function createRefrigeratorFigure(language, depth) {
  const lesson = refrigeratorLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');

  if (depth === 'overview') {
    const figure = make('figure');
    figure.className = 'lesson-loop-figure';
    const loop = make('dl');
    loop.className = 'lesson-loop';
    const support = make('dl');
    support.className = 'lesson-loop-support';
    for (const index of [0, 1, 3, 2, 4, 5]) {
      const card = make('div');
      card.append(make('dt', pillarGlossary[language][index]), make('dd', lesson.pillars[index]));
      (index < 4 ? loop : support).append(card);
    }
    const feedback = make('p', lesson.feedback);
    feedback.className = 'lesson-loop-feedback';
    figure.append(make('figcaption', lesson.caption), loop, feedback, support);
    section.append(figure);
  }

  if (depth === 'application') {
    section.className = 'lesson-comparison';
    const format = new Intl.NumberFormat(language).format;
    const heatLoads = [25, 95];
    const coolingRate = 75;
    const label = make('label', lesson.choice);
    const select = make('select');
    lesson.conditions.forEach((condition, index) => select.append(new Option(condition, String(index))));
    label.append(select);
    const view = make('div');
    view.setAttribute('aria-live', 'polite');
    view.setAttribute('aria-atomic', 'true');
    const rates = make('dl');
    rates.className = 'lesson-loop-support';
    const values = lesson.rates.map(text => {
      const card = make('div');
      const value = make('dd');
      card.append(make('dt', text), value);
      rates.append(card);
      return value;
    });
    const outcome = make('p');
    values[1].append(make('bdi', format(coolingRate) + ' ' + lesson.watts));
    function showCondition() {
      const index = select.selectedIndex;
      values[0].replaceChildren(make('bdi', format(heatLoads[index]) + ' ' + lesson.watts));
      outcome.textContent = lesson.outcomes[index];
    }
    select.addEventListener('change', showCondition);
    showCondition();
    view.append(rates, outcome);
    section.append(label, view);
  }

  if (depth !== 'application') {
    const citation = make('p');
    citation.append(link(lesson.source, 'https://www1.eere.energy.gov/buildings/appliance_standards/pdfs/refrig_finalrule_tsd.pdf'));
    section.append(citation);
  }
  return section;
}
