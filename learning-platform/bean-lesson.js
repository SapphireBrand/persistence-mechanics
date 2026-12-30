const beanLesson = {
  en: {
    overview: [
      'Follow one bean seedling after its first true leaves have expanded and begun exporting sugars. Its tissues stay viable as it grows. Spirogyra adds broadly similar cells to a row. The seedling adds specialization: a root hair cell helps take up resources, and different tissues cooperate to deliver them where they are needed.',
      'Roots take up water and minerals. Mature leaves use light to make sugars. Xylem carries water and minerals toward leaves, and phloem carries sugars to growing tissues, including roots. Each organ does its own job using what arrives at its interfaces.',
      'Look at the same exchange at two scales. Water delivered to the xylem is an output of the root. For the whole seedling, that handoff is internal. The boundary determines which supplies and deliveries we have to specify.',
    ],
    application: [
      'Follow a single exchange first, then look for its effects elsewhere in the plant. In each case, ask which subsystem still works, which delivery has fallen short, and what Margin could buy time.',
    ],
    formal: [
      'For each subsystem, specify what must arrive, where it must arrive, and at what rate or within what range. The leaf’s water requirement can be assessed at its vascular interface. How uptake happens belongs inside the root’s description. Root machinery counts as the root’s Capacity, and the sugar it needs enters through an interface.',
      'The table applies the six pillars at the scale of a root, the vascular transport subsystem, and the whole seedling. Taken together, the parts and their connected interfaces account for the individual plant’s persistence. The next chapter follows a human whose subsystems must coordinate as exertion changes.',
    ],
    hierarchyTitle: 'From a specialized cell to the individual plant',
    hierarchy: ['Root hair cell', 'Root epidermis', 'Root', 'Bean seedling'],
    exchangeTitle: 'Selected exchanges between roots and leaves',
    leafBoundary: 'At the leaf surface · Leaves receive light and take in carbon dioxide. Water vapor and oxygen leave.',
    rootBoundary: 'At the root surface · Water and dissolved minerals enter.',
    plantBoundary: 'Individual bean seedling',
    organs: [
      ['Leaves', 'Make and export sugars. Need water from the roots.'],
      ['Roots', 'Take up water and minerals. Need sugars for maintenance and growth.'],
    ],
    paths: ['↑ Xylem · Water and minerals from roots to leaves', '↓ Phloem · Sugars from leaves to roots'],
    trials: [
      ['Water still reaches the leaves, but sugars stop reaching the roots', 'The seedling can look healthy for a time. Root reserves can cover some demand. If the shortfall continues, root maintenance and water uptake may decline. The first failed exchange was sugar delivery.'],
      ['Roots take up water, but too little reaches the leaves', 'Uptake can still be working. Check the water delivered at the leaf interface. A transport shortfall can leave leaves undersupplied even while roots absorb water.'],
    ],
    columns: ['Pillar', 'Root', 'Vascular transport', 'Whole seedling'],
    tableCaption: 'The six pillars at three boundaries',
    rows: [
      ['Root hairs, tissues, and uptake pathways.', 'Functional xylem and phloem pathways.', 'Roots, leaves, stems, and vascular tissues.'],
      ['Local signals reflect conditions relevant to uptake and growth.', 'The physical routing embodies which regions are connected.', 'Distributed signals reflect hydration and the balance of sugar supply and demand.'],
      ['Water and ions move through root tissues into xylem. Sugars arrive through phloem.', 'Xylem carries water and minerals. Phloem loads, carries, and unloads sugars.', 'The plant exchanges with air and soil and moves materials among organs.'],
      ['Selective transport and barriers regulate which solutes reach the vascular stream.', 'Selective loading and unloading help regulate exchanges with phloem.', 'Stomatal and growth regulation adjust water loss and resource demand.'],
      ['Maintenance, growth, and active ion uptake consume resources.', 'Maintaining pathways and actively moving solutes where required consume resources.', 'Maintenance, transport, and growth require energy, materials, and time.'],
      ['Spare uptake capacity and stored carbohydrates cushion shortfalls.', 'Headroom between transport demand and available delivery capacity.', 'Water and carbohydrate reserves and spare transport capacity buffer interruptions.'],
    ],
    source: 'Experimental study of transport in bean seedlings',
  },
  es: {
    overview: [
      'Sigue una plántula de frijol después de que sus primeras hojas verdaderas se expandan y empiecen a exportar azúcares. Sus tejidos se mantienen viables mientras crece. La espirógira añade células similares a una fila. La plántula incorpora la especialización: un pelo radicular ayuda a captar recursos y distintos tejidos cooperan para llevarlos donde hacen falta.',
      'Las raíces absorben agua y minerales. Las hojas maduras usan la luz para producir azúcares. El xilema lleva agua y minerales hacia las hojas y el floema lleva azúcares a tejidos en crecimiento, incluidas las raíces. Cada órgano cumple su función con lo que recibe a través de sus interfaces.',
      'Observa el mismo intercambio en dos escalas. El agua que llega al xilema es una salida de la raíz. Para toda la plántula, esa transferencia es interna. El límite determina qué entradas y entregas hay que especificar.',
    ],
    application: [
      'Sigue primero un intercambio y después busca sus efectos en el resto de la planta. En cada caso, pregunta qué subsistema sigue funcionando, qué entrega es insuficiente y qué Margen puede dar tiempo.',
    ],
    formal: [
      'Para cada subsistema, especifica qué debe llegar, dónde y a qué ritmo o dentro de qué intervalo. El agua que necesita la hoja se puede evaluar en su interfaz vascular. La forma de absorberla queda dentro de la descripción de la raíz. La maquinaria de la raíz es parte de su Capacidad, y los azúcares que necesita entran por una interfaz.',
      'La tabla aplica los seis pilares a la raíz, al transporte vascular y a toda la plántula. Las partes y sus interfaces conectadas explican juntas la persistencia de la planta. El próximo capítulo sigue a una persona cuyos subsistemas deben coordinarse cuando cambia el esfuerzo.',
    ],
    hierarchyTitle: 'De una célula especializada a la planta individual',
    hierarchy: ['Célula de pelo radicular', 'Epidermis de la raíz', 'Raíz', 'Plántula de frijol'],
    exchangeTitle: 'Intercambios entre raíces y hojas',
    leafBoundary: 'Superficie de la hoja · Recibe luz y dióxido de carbono. Libera vapor de agua y oxígeno.',
    rootBoundary: 'Superficie de la raíz · Entran agua y minerales disueltos.',
    plantBoundary: 'Plántula de frijol individual',
    organs: [
      ['Hojas', 'Producen y exportan azúcares. Necesitan agua de las raíces.'],
      ['Raíces', 'Absorben agua y minerales. Necesitan azúcares para mantenerse y crecer.'],
    ],
    paths: ['↑ Xilema · Agua y minerales de las raíces a las hojas', '↓ Floema · Azúcares de las hojas a las raíces'],
    trials: [
      ['El agua sigue llegando a las hojas, pero los azúcares dejan de llegar a las raíces', 'La plántula puede parecer sana durante un tiempo. Las reservas de la raíz cubren parte de la demanda. Si continúa la falta, pueden deteriorarse el mantenimiento y la absorción de agua. El primer intercambio que falló fue la entrega de azúcares.'],
      ['Las raíces absorben agua, pero llega demasiado poca a las hojas', 'La absorción puede seguir funcionando. Comprueba cuánto se entrega en la interfaz de la hoja. Un fallo de transporte puede dejar a las hojas sin suficiente agua aunque las raíces la absorban.'],
    ],
    columns: ['Pilar', 'Raíz', 'Transporte vascular', 'Plántula entera'],
    tableCaption: 'Los seis pilares en tres límites',
    rows: [
      ['Pelos radiculares, tejidos y vías de absorción.', 'Vías funcionales de xilema y floema.', 'Raíces, hojas, tallos y tejidos vasculares.'],
      ['Las señales locales reflejan condiciones de absorción y crecimiento.', 'El trazado físico representa qué regiones están conectadas.', 'Las señales distribuidas reflejan la hidratación y el balance entre oferta y demanda de azúcares.'],
      ['Agua e iones pasan por la raíz al xilema. Los azúcares llegan por el floema.', 'El xilema lleva agua y minerales. El floema carga, transporta y descarga azúcares.', 'La planta intercambia con el aire y el suelo y mueve materiales entre órganos.'],
      ['El transporte selectivo y las barreras regulan qué solutos llegan al sistema vascular.', 'La carga y descarga selectivas ayudan a regular los intercambios del floema.', 'La regulación estomática y del crecimiento ajusta la pérdida de agua y la demanda.'],
      ['El mantenimiento, el crecimiento y la absorción activa de iones consumen recursos.', 'Mantener las vías y mover solutos activamente cuando hace falta consume recursos.', 'El mantenimiento, el transporte y el crecimiento requieren energía, materiales y tiempo.'],
      ['La capacidad adicional de absorción y los carbohidratos almacenados amortiguan las carencias.', 'Holgura entre la demanda y la capacidad de entrega.', 'Las reservas de agua y carbohidratos y la capacidad adicional de transporte amortiguan interrupciones.'],
    ],
    source: 'Estudio experimental del transporte en plántulas de frijol',
  },
  ar: {
    overview: [
      'تتبّع شتلة فاصولياء واحدة بعد أن تتّسع أوراقها الحقيقية الأولى وتبدأ في تصدير السكريات. تبقى أنسجتها حيّة وقادرة على العمل وهي تنمو. تضيف الإسبيروجيرا خلايا متشابهة إلى صفّ واحد. أما الشتلة فتضيف التخصّص: تساعد خلية الشعيرة الجذرية في الامتصاص، وتتعاون أنسجة مختلفة لإيصال الموارد إلى حيث تلزم.',
      'تمتصّ الجذور الماء والمعادن. وتستخدم الأوراق الناضجة الضوء لصنع السكريات. ينقل الخشب الماء والمعادن نحو الأوراق، وينقل اللحاء السكريات إلى الأنسجة النامية، ومنها الجذور. ويؤدّي كل عضو عمله بما يصله عبر واجهاته.',
      'انظر إلى التبادل نفسه على مقياسين. الماء الذي يصل إلى الخشب من مخرجات الجذر. أما بالنسبة إلى الشتلة بأكملها فهذا التبادل داخلي. وتحدّد الحدود ما يجب وصفه من مدخلات ومخرجات.',
    ],
    application: [
      'تتبّع تبادلًا واحدًا أولًا، ثم ابحث عن آثاره في بقية النبات. اسأل في كل حالة أيّ نظام فرعي ما زال يعمل، وما الذي لم يصل بالقدر الكافي، وأيّ هامش يمكنه أن يكسب الشتلة وقتًا.',
    ],
    formal: [
      'لكل نظام فرعي حدّد ما يجب أن يصل، وأين، وبأيّ معدل أو ضمن أيّ نطاق. يمكن تقييم حاجة الورقة إلى الماء عند واجهتها الوعائية. أما طريقة الامتصاص فتبقى ضمن وصف الجذر. تدخل آليات الجذر في سعته، وتصل السكريات التي يحتاج إليها عبر واجهة.',
      'يطبّق الجدول الركائز الست على الجذر ونظام النقل الوعائي والشتلة كلها. وتفسّر الأجزاء وواجهاتها المتصلة معًا استمرار النبات الفرد. ويتناول الفصل التالي كيف تتناسق أنظمة الإنسان الفرعية مع تغيّر المجهود.',
    ],
    hierarchyTitle: 'من خلية متخصّصة إلى نبات كامل',
    hierarchy: ['خلية شعيرة جذرية', 'بشرة الجذر', 'الجذر', 'شتلة الفاصولياء'],
    exchangeTitle: 'تبادلات بين الجذور والأوراق',
    leafBoundary: 'عند سطح الورقة · يصل الضوء وثاني أكسيد الكربون، ويخرج بخار الماء والأكسجين.',
    rootBoundary: 'عند سطح الجذر · يدخل الماء والمعادن الذائبة.',
    plantBoundary: 'شتلة فاصولياء واحدة',
    organs: [
      ['الأوراق', 'تصنع السكريات وتصدّرها، وتحتاج إلى ماء الجذور.'],
      ['الجذور', 'تمتصّ الماء والمعادن، وتحتاج إلى السكريات للصيانة والنموّ.'],
    ],
    paths: ['↑ الخشب · الماء والمعادن من الجذور إلى الأوراق', '↓ اللحاء · السكريات من الأوراق إلى الجذور'],
    trials: [
      ['يستمر وصول الماء إلى الأوراق، لكن تتوقّف السكريات عن الوصول إلى الجذور', 'قد تبدو الشتلة سليمة لبعض الوقت. وتغطّي احتياطيات الجذور جزءًا من الطلب. وإذا استمرّ النقص، فقد تتراجع صيانة الجذور وقدرتها على امتصاص الماء. كان أول تبادل تعطل هو إيصال السكريات.'],
      ['تمتصّ الجذور الماء، لكن لا يصل منه ما يكفي إلى الأوراق', 'قد يظلّ الامتصاص سليمًا. تحقّق من الماء المتاح عند واجهة الورقة. وقد يترك قصور النقل الأوراق دون ما يكفيها رغم امتصاص الجذور للماء.'],
    ],
    columns: ['الركيزة', 'الجذر', 'النقل الوعائي', 'الشتلة كاملةً'],
    tableCaption: 'الركائز الست عند ثلاثة حدود',
    rows: [
      ['الشعيرات الجذرية والأنسجة ومسارات الامتصاص.', 'مسارات الخشب واللحاء العاملة.', 'الجذور والأوراق والسيقان والأنسجة الوعائية.'],
      ['تعكس الإشارات المحلية ظروف الامتصاص والنموّ.', 'يجسّد ترتيب المسارات المناطق المتّصلة.', 'تعكس الإشارات الموزّعة حالة الماء وتوازن عرض السكريات والطلب عليها.'],
      ['ينتقل الماء والأيونات عبر أنسجة الجذر إلى الخشب، وتصل السكريات عبر اللحاء.', 'ينقل الخشب الماء والمعادن، ويستقبل اللحاء السكريات وينقلها ويسلّمها.', 'يتبادل النبات الموادّ مع الهواء والتربة وينقلها بين أعضائه.'],
      ['يضبط النقل الانتقائي والحواجز أيّ موادّ مذابة تصل إلى المسار الوعائي.', 'يساعد الإدخال والإخراج الانتقائيان في ضبط تبادلات اللحاء.', 'يضبط تنظيم الثغور والنموّ فقد الماء والطلب على الموارد.'],
      ['تستهلك الصيانة والنموّ والامتصاص النشط للأيونات موارد.', 'تستهلك صيانة المسارات ونقل الموادّ المذابة بنشاط عند الحاجة موارد.', 'تحتاج الصيانة والنقل والنموّ إلى الطاقة والموادّ والوقت.'],
      ['تخفّف سعة الامتصاص الإضافية والكربوهيدرات المخزّنة أثر النقص.', 'الفارق بين الطلب على النقل وقدرة المسارات على الإيصال.', 'تخفّف احتياطيات الماء والكربوهيدرات وسعة النقل الإضافية أثر الانقطاع.'],
    ],
    source: 'دراسة تجريبية للنقل في شتلات الفاصولياء',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(beanLesson)) {
  locales[language].content ??= {};
  locales[language].content['bean-seedling'] = {overview, application, formal};
}

function createBeanFigure(language, depth) {
  const lesson = beanLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'bean-figure';
  if (depth === 'overview') {
    const composition = make('figure');
    const hierarchy = make('ol');
    hierarchy.className = 'bean-hierarchy';
    hierarchy.append(...lesson.hierarchy.map(label => make('li', label)));
    composition.append(make('figcaption', lesson.hierarchyTitle), hierarchy);

    const exchange = make('figure');
    const boundary = make('div');
    boundary.className = 'bean-exchange';
    const organs = lesson.organs.map(([name, job]) => {
      const organ = make('div');
      organ.className = 'bean-organ';
      organ.append(make('strong', name), make('span', job));
      return organ;
    });
    const paths = make('div');
    paths.className = 'bean-paths';
    paths.append(...lesson.paths.map(path => make('div', path)));
    boundary.append(make('strong', lesson.plantBoundary), organs[0], paths, organs[1]);
    exchange.append(make('figcaption', lesson.exchangeTitle), make('div', lesson.leafBoundary),
      boundary, make('div', lesson.rootBoundary));
    section.append(composition, exchange);
  } else if (depth === 'application') {
    for (const [prompt, answer] of lesson.trials) {
      const details = make('details');
      details.append(make('summary', prompt), make('p', answer));
      section.append(details);
    }
  } else {
    const table = make('table');
    const head = make('thead');
    const headers = make('tr');
    headers.append(...lesson.columns.map(label => Object.assign(make('th', label), {scope: 'col'})));
    head.append(headers);
    const body = make('tbody');
    pillarGlossary[language].forEach((name, index) => {
      const row = make('tr');
      row.append(Object.assign(make('th', name), {scope: 'row'}),
        ...lesson.rows[index].map(value => make('td', value)));
      body.append(row);
    });
    table.append(make('caption', lesson.tableCaption), head, body);
    const scroll = make('div');
    scroll.className = 'pillar-matrix';
    scroll.tabIndex = 0;
    scroll.setAttribute('role', 'region');
    scroll.setAttribute('aria-label', lesson.tableCaption);
    scroll.append(table);
    const citation = make('p');
    citation.append(link(lesson.source, 'https://academic.oup.com/aob/article-abstract/34/4/889/250740'));
    section.append(scroll, citation);
  }
  return section;
}
