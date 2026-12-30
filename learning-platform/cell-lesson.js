const cellLesson = {
  en: {
    overview: [
      'Follow one animal cell over an interval in which it stays alive without dividing. It keeps conditions inside its membrane viable while it uses energy, replaces proteins, and moves ions. That persistence comes from several persistent subsystems doing their own jobs through connected interfaces.',
      'For membrane transport, ATP is a required input. The transport subsystem needs enough usable ATP at the pumps, and it can be described without modeling how the cell makes it. Step back to the whole cell and that same exchange is internal.',
      'This is what independence means here: each subsystem has its own six pillars and can be described by what it requires and delivers. The whole persists when the parts keep working and their outputs meet one another’s input requirements.',
    ],
    application: [
      'Use the diagram as a diagnostic tool. When the cell falls out of its viable range, ask whether a subsystem has failed or whether an exchange between working parts has fallen short.',
    ],
    formal: [
      'Set the boundary before assigning Capacity. At the membrane transport boundary, the transport machinery is inside. The ATP production machinery belongs to a different subsystem. The environment relevant to transport is specified by its interfaces: usable ATP at the pumps, ions on the two sides of the membrane, and the transport it must deliver.',
      'The table maps the six pillars onto three selected subsystems. At the whole-cell boundary, nutrients and oxygen can enter and waste products and heat can leave. To explain the whole cell’s persistence, account for the subsystems and how their interfaces connect.',
    ],
    caption: 'Three connected subsystems inside one cell',
    input: 'Inputs across the cell boundary · Nutrients and oxygen',
    output: 'Outputs across the cell boundary · Waste products and heat',
    boundary: 'Cell boundary · Viable internal conditions',
    names: ['ATP supply', 'Protein renewal', 'Membrane transport'],
    jobs: ['Replenishes ATP as it is used.', 'Replaces worn proteins.', 'Maintains usable ion gradients.'],
    exchanges: [
      'ATP supply provides usable ATP to protein renewal and membrane transport.',
      'Protein renewal provides working replacement proteins to membrane transport.',
      'Membrane transport helps maintain the internal ion conditions in which the other subsystems operate.',
    ],
    trials: [
      ['The cell still makes ATP, but too little is available at the pumps', 'The ATP machinery and the pumps can both remain intact. The exchange falls short at the transport boundary, so pumping can decline and the ion gradient can weaken.'],
      ['ATP is available, but worn pumps are no longer replaced', 'Transport may continue with the working pumps that remain. As they wear out, the renewal shortfall can reduce transport Capacity.'],
      ['ATP production changes while the pumps receive the same usable supply', 'The transport subsystem’s ATP requirement is still met. Its description at that interface can stay the same.'],
    ],
    pillar: 'Pillar',
    tableCaption: 'The six pillars inside each subsystem boundary',
    rows: [
      ['Machinery that replenishes ATP.', 'Machinery that builds and replaces proteins.', 'Membrane and working transport proteins.'],
      ['Molecular signals reflect ATP availability and demand.', 'Instructions specify which proteins to make.', 'Ion gradients embody differences across the membrane.'],
      ['ATP becomes available to users, and spent forms such as ADP return to the supply cycle.', 'Instructions are read and usable proteins reach the places they are needed.', 'Ions move selectively across the membrane.'],
      ['Regulation adjusts ATP production as demand changes.', 'Regulation adjusts which proteins are made and how much is made.', 'Gating and pump activity constrain ion movement.'],
      ['Replenishment uses chemical resources and takes time.', 'Renewal takes materials, energy, and time.', 'Active ion pumping uses ATP.'],
      ['Spare production rate above ordinary demand.', 'Spare renewal capacity to replace additional losses.', 'Spare pumping capacity above the ordinary ion leak.'],
    ],
    source: 'Experimental study of ATP-dependent ion transport',
  },
  es: {
    overview: [
      'Sigue una célula animal durante un intervalo en el que sigue viva sin dividirse. Mantiene condiciones viables dentro de su membrana mientras usa energía, repone proteínas y mueve iones. Su persistencia depende de subsistemas que cumplen sus propias funciones mediante interfaces conectadas.',
      'Para el transporte de membrana, el ATP es una entrada necesaria. El subsistema requiere suficiente ATP utilizable en las bombas y puede describirse sin detallar cómo lo produce la célula. Desde el límite de la célula entera, ese intercambio es interno.',
      'Aquí la independencia significa que cada subsistema tiene sus propios seis pilares y puede describirse por lo que necesita y entrega. El conjunto perdura cuando sus partes siguen funcionando y sus salidas satisfacen las necesidades de entrada de las demás.',
    ],
    application: [
      'Usa el diagrama para orientar el diagnóstico. Cuando la célula sale de su intervalo viable, pregunta si falló un subsistema o si un intercambio entre partes operativas resultó insuficiente.',
    ],
    formal: [
      'Fija el límite antes de asignar la Capacidad. En el transporte de membrana queda dentro la maquinaria de transporte. La producción de ATP pertenece a otro subsistema. El entorno relevante se especifica en las interfaces: ATP utilizable en las bombas, iones a ambos lados de la membrana y el transporte que debe proporcionar.',
      'La tabla aplica los seis pilares a tres subsistemas. En el límite de la célula entera pueden entrar nutrientes y oxígeno y salir desechos y calor. Para explicar la persistencia de la célula, hay que describir sus subsistemas y cómo se conectan sus interfaces.',
    ],
    caption: 'Tres subsistemas conectados dentro de una célula',
    input: 'Entradas a través del límite celular · Nutrientes y oxígeno',
    output: 'Salidas a través del límite celular · Desechos y calor',
    boundary: 'Límite celular · Condiciones internas viables',
    names: ['Suministro de ATP', 'Renovación de proteínas', 'Transporte de membrana'],
    jobs: ['Repone el ATP a medida que se usa.', 'Sustituye proteínas deterioradas.', 'Mantiene gradientes iónicos útiles.'],
    exchanges: [
      'El suministro de ATP entrega ATP utilizable a la renovación de proteínas y al transporte de membrana.',
      'La renovación de proteínas entrega reemplazos funcionales al transporte de membrana.',
      'El transporte de membrana ayuda a mantener las condiciones iónicas internas en las que funcionan los otros subsistemas.',
    ],
    trials: [
      ['La célula sigue produciendo ATP, pero llega demasiado poco a las bombas', 'La maquinaria de producción y las bombas pueden seguir intactas. El intercambio es insuficiente en el límite del transporte, por lo que pueden disminuir el bombeo y el gradiente iónico.'],
      ['Hay ATP disponible, pero dejan de sustituirse las bombas deterioradas', 'Las bombas operativas pueden mantener el transporte un tiempo. Al deteriorarse, la falta de renovación puede reducir la Capacidad de transporte.'],
      ['Cambia la producción de ATP y las bombas siguen recibiendo el mismo suministro utilizable', 'El requisito de ATP del transporte sigue cumpliéndose. Su descripción en esa interfaz puede mantenerse.'],
    ],
    pillar: 'Pilar',
    tableCaption: 'Los seis pilares dentro del límite de cada subsistema',
    rows: [
      ['Maquinaria que repone el ATP.', 'Maquinaria que produce y sustituye proteínas.', 'Membrana y proteínas de transporte funcionales.'],
      ['Señales moleculares reflejan la disponibilidad y la demanda de ATP.', 'Las instrucciones especifican qué proteínas fabricar.', 'Los gradientes iónicos representan diferencias a través de la membrana.'],
      ['El ATP llega a los procesos que lo usan y formas agotadas como el ADP regresan al ciclo de suministro.', 'Se leen instrucciones y las proteínas llegan a donde hacen falta.', 'Los iones atraviesan la membrana de forma selectiva.'],
      ['La regulación ajusta la producción de ATP según la demanda.', 'La regulación ajusta qué proteínas se fabrican y en qué cantidad.', 'La apertura de canales y la actividad de las bombas limitan el movimiento de iones.'],
      ['La reposición consume recursos químicos y tiempo.', 'La renovación consume materiales, energía y tiempo.', 'El bombeo activo de iones consume ATP.'],
      ['Ritmo de producción adicional sobre la demanda habitual.', 'Capacidad de renovación adicional para cubrir pérdidas.', 'Capacidad de bombeo por encima de la fuga iónica habitual.'],
    ],
    source: 'Estudio experimental del transporte iónico dependiente de ATP',
  },
  ar: {
    overview: [
      'تتبّع خلية حيوانية واحدة تبقى حيّة من دون انقسام خلال فترة محدّدة. تحافظ على ظروف ملائمة للحياة داخل غشائها فيما تستخدم الطاقة وتستبدل البروتينات وتنقل الأيونات. ويعتمد استمرارها على أنظمة فرعية يؤدّي كل منها عمله عبر واجهات مترابطة.',
      'يحتاج النقل عبر الغشاء إلى ATP بوصفه مدخلًا. ويكفي لوصف هذا الشرط معرفة مقدار ATP القابل للاستخدام عند المضخّات من دون تمثيل طريقة صنعه. وعند النظر إلى الخلية بكاملها يكون هذا التبادل داخليًا.',
      'يعني الاستقلال هنا أن لكل نظام فرعي ركائزه الست، وأن وصفه يحدّد ما يحتاج إليه وما يقدّمه. ويستمر الكل حين تواصل الأجزاء عملها وتلبّي مخرجات كل منها متطلّبات مدخلات الأجزاء الأخرى.',
    ],
    application: [
      'استخدم الرسم للتشخيص. حين تخرج الخلية عن نطاق الظروف الملائمة للحياة، اسأل هل تعطّل نظام فرعي أم أصبح التبادل بين أجزاء تعمل غير كافٍ.',
    ],
    formal: [
      'حدّد الحدود قبل إسناد السعة. تقع آليات النقل داخل حدود نظام النقل عبر الغشاء، أما آليات إنتاج ATP فتنتمي إلى نظام فرعي آخر. وتحدّد الواجهات ما يهمّ النقل في محيطه: ATP قابل للاستخدام عند المضخّات، وأيونات على جانبي الغشاء، والنقل الذي ينبغي أن يحقّقه.',
      'يطبّق الجدول الركائز الست على ثلاثة أنظمة فرعية مختارة. وعند حدود الخلية كلها قد تدخل المغذّيات والأكسجين وتخرج الفضلات والحرارة. ويتطلّب تفسير استمرار الخلية وصف أنظمتها الفرعية وكيفية اتّصال واجهاتها.',
    ],
    caption: 'ثلاثة أنظمة فرعية مترابطة داخل خلية واحدة',
    input: 'مدخلات عبر حدود الخلية · المغذّيات والأكسجين',
    output: 'مخرجات عبر حدود الخلية · الفضلات والحرارة',
    boundary: 'حدود الخلية · ظروف داخلية ملائمة للحياة',
    names: ['إمداد ATP', 'تجديد البروتينات', 'النقل عبر الغشاء'],
    jobs: ['يعوّض ATP مع استخدامه.', 'يستبدل البروتينات التالفة.', 'يحافظ على تدرّجات أيونية قابلة للاستخدام.'],
    exchanges: [
      'يقدّم نظام الإمداد ATP القابل للاستخدام إلى نظامَي تجديد البروتينات والنقل عبر الغشاء.',
      'يقدّم نظام التجديد بروتينات بديلة تعمل في نظام النقل عبر الغشاء.',
      'يساعد النقل عبر الغشاء على حفظ الظروف الأيونية الداخلية التي تعمل في ظلّها الأنظمة الفرعية الأخرى.',
    ],
    trials: [
      ['تواصل الخلية إنتاج ATP ولا يصل ما يكفي منه إلى المضخّات', 'قد تبقى آليات الإنتاج والمضخّات سليمة. ويقصر التبادل عند واجهة النقل، فيمكن أن يضعف الضخ ويقلّ التدرّج الأيوني.'],
      ['يتوفّر ATP لكن لا تُستبدل المضخّات التالفة', 'قد يستمر النقل بالمضخّات السليمة لبعض الوقت. ومع تدهورها، قد يقلّل ضعف التجديد سعة النقل.'],
      ['يتغيّر إنتاج ATP مع بقاء الإمداد القابل للاستخدام عند المضخّات كما هو', 'يبقى شرط ATP للنقل مستوفًى. ويمكن أن يظلّ وصفه عند هذه الواجهة كما هو.'],
    ],
    pillar: 'الركيزة',
    tableCaption: 'الركائز الست داخل حدود كل نظام فرعي',
    rows: [
      ['آليات تعويض ATP.', 'آليات بناء البروتينات واستبدالها.', 'الغشاء وبروتينات النقل العاملة.'],
      ['تعكس الإشارات الجزيئية مدى توفّر ATP والطلب عليه.', 'تحدّد التعليمات البروتينات التي ينبغي صنعها.', 'تجسّد التدرّجات الأيونية الفروق بين جانبي الغشاء.'],
      ['يصل ATP إلى العمليات التي تستخدمه وتعود أشكال مستنفدة مثل ADP إلى دورة الإمداد.', 'تُقرأ التعليمات وتصل البروتينات القابلة للاستخدام إلى حيث تلزم.', 'تنتقل الأيونات عبر الغشاء بصورة انتقائية.'],
      ['يضبط التنظيم إنتاج ATP مع تغيّر الطلب.', 'يضبط التنظيم أنواع البروتينات المنتجة وكمياتها.', 'يقيّد فتح القنوات ونشاط المضخّات حركة الأيونات.'],
      ['يستهلك التعويض موارد كيميائية ويستغرق وقتًا.', 'يتطلّب التجديد مواد وطاقة ووقتًا.', 'يستهلك الضخ الأيوني النشط ATP.'],
      ['معدل إنتاج احتياطي فوق الطلب المعتاد.', 'سعة تجديد إضافية لتعويض الفاقد.', 'سعة ضخ إضافية فوق تسرّب الأيونات المعتاد.'],
    ],
    source: 'دراسة تجريبية للنقل الأيوني المعتمد على ATP',
  },
};

for (const [language, {overview, application, formal}] of Object.entries(cellLesson)) {
  locales[language].content ??= {};
  locales[language].content.cell = {overview, application, formal};
}

function createCellFigure(language, depth) {
  const lesson = cellLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make(depth === 'overview' ? 'figure' : 'div');
  section.className = 'cell-figure';
  if (depth === 'overview') {
    const boundary = make('div');
    boundary.className = 'cell-boundary';
    const subsystems = make('div');
    subsystems.className = 'cell-subsystems';
    lesson.names.forEach((name, index) => {
      const unit = make('div');
      unit.append(make('strong', name), make('span', lesson.jobs[index]));
      subsystems.append(unit);
    });
    const exchanges = make('ul');
    exchanges.className = 'cell-exchanges';
    exchanges.append(...lesson.exchanges.map(exchange => make('li', exchange)));
    boundary.append(make('strong', lesson.boundary), subsystems, exchanges);
    section.append(make('figcaption', lesson.caption), make('div', lesson.input), boundary, make('div', lesson.output));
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
    headers.append(...[lesson.pillar, ...lesson.names].map(label =>
      Object.assign(make('th', label), {scope: 'col'})));
    head.append(headers);
    const body = make('tbody');
    pillarGlossary[language].forEach((pillar, index) => {
      const row = make('tr');
      row.append(Object.assign(make('th', pillar), {scope: 'row'}),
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
    citation.append(link(lesson.source, 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2228754/'));
    section.append(scroll, citation);
  }
  return section;
}
