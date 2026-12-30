const bakeryLesson = {
  en: {
    overview: [
      'The bakery opens at seven. The morning crew has to hand over the right kinds of bread, in the promised quantities, ready to sell. Tomorrow a different baker may be on shift. The work cell persists if it can keep delivering the same service day after day.',
      'Draw the boundary around production. Inside are the crew on duty, its equipment, and the work from receiving the batch plan to handing over labeled trays. Taking orders and selling bread are separate jobs. Their effects reach the production crew through an order list, deadlines, and the requirements for accepting a tray.',
      'Each baker is a persistent individual. The work cell depends on what each role provides through its interfaces. An incoming baker can use a different routine if the handoff gives them the current plan and enough time to deliver the promised bread.',
    ],
    application: [
      'Now look from the bakery business boundary. Order intake, procurement, baking, and counter service can be treated as distinct work cells. A person may cover several roles. The partitions identify the work and the handoffs.',
      'Trace a missed morning delivery to the first exchange that fell short. The trouble may be visible at the counter even if it began long before the trays arrived.',
    ],
    formal: [
      'Define the production contract for each bread type. The counter must receive at least the promised number of loaves that meet the agreed quality standard by the receiving deadline. A tray that arrives late fails the time requirement for that shift. The work cell’s persistence is the repeated ability to meet that contract.',
      'At the work cell boundary, the crew and equipment available to production are Capacity. The order list, ingredients, and utilities arrive through interfaces. At the business boundary, handing bread to the counter is an internal exchange. The next chapter asks what happens when the business loses its usual supply of walk-in customers.',
    ],
    flowTitle: 'The production work cell',
    flow: [
      ['Inputs', 'Batch plan, quantities, deadlines, ingredients, and utilities'],
      ['Inside production', 'Crew and equipment prepare, bake, check, and label each batch'],
      ['Outputs', 'Accepted bread in the promised quantities at the counter by opening'],
    ],
    businessTitle: 'Handoffs inside the bakery business',
    business: [
      ['Order intake', 'Sends quantities and deadlines to production.'],
      ['Procurement', 'Makes ingredients available before prep.'],
      ['Production', 'Delivers labeled bread to the counter by opening.'],
      ['Counter service', 'Serves customers and reports sales and leftovers for the next plan.'],
    ],
    trials: [
      ['An equally skilled baker arrives without the order list or pickup times', 'The crew still has the Capacity to bake. The handoff Protocol failed, leaving the baker without the Map needed to fulfill the orders.'],
      ['A batch fails a quality check, and ingredients and oven time are available for a replacement', 'The shift lead can use that Margin to make a replacement. The delivery succeeds if the replacement meets quality, quantity, and timing requirements.'],
      ['Every promised loaf passes inspection, but the trays arrive after opening', 'The production work cell met the quantity and quality requirements. It missed the deadline at its output interface.'],
    ],
    pillars: [
      'The crew on shift, mixers, ovens, benches, and tools available to production.',
      'Recipes, batch plans, quantities, pickup times, and records of ingredients on hand.',
      'The shift handoff conveys the plan and work in progress. Trays are labeled and handed to the counter.',
      'The shift lead sets priorities and decides how to respond to shortages, delays, and failed quality checks.',
      'Each batch takes ingredients, labor, oven energy, and time.',
      'Spare stock, unbooked oven time, and trained backup coverage absorb disruptions.',
    ],
  },
  es: {
    overview: [
      'La panadería abre a las siete. El equipo de la mañana debe entregar los tipos de pan correctos, en las cantidades prometidas y listos para vender. Mañana puede estar de turno otra persona. La célula de trabajo perdura si puede seguir prestando el mismo servicio día tras día.',
      'Traza el límite alrededor de la producción. Dentro están el equipo de turno, sus herramientas y el trabajo desde recibir el plan de hornadas hasta entregar las bandejas etiquetadas. Tomar pedidos y vender son tareas distintas. Sus efectos llegan a producción mediante la lista de pedidos, los plazos y los criterios de recepción.',
      'Cada panadero es un individuo persistente. La célula de trabajo depende de lo que aporta cada función a través de sus interfaces. Quien entra de turno puede seguir otra rutina si recibe el plan vigente y dispone de tiempo para entregar el pan prometido.',
    ],
    application: [
      'Ahora mira la panadería desde el límite del negocio. La toma de pedidos, el abastecimiento, la producción y la atención en el mostrador pueden tratarse como células de trabajo distintas. Una persona puede cubrir varias funciones. Las divisiones identifican las tareas y sus entregas.',
      'Rastrea una entrega tardía hasta el primer intercambio que falló. El problema puede hacerse visible en el mostrador aunque haya comenzado mucho antes de que llegaran las bandejas.',
    ],
    formal: [
      'Define el compromiso de producción para cada tipo de pan. El mostrador debe recibir al menos la cantidad prometida, con la calidad acordada y dentro del plazo de recepción. Una bandeja tardía incumple el plazo de ese turno. La persistencia de la célula consiste en poder cumplir ese compromiso repetidamente.',
      'En el límite de producción, el equipo humano y los medios disponibles son la Capacidad. La lista de pedidos, los ingredientes y los servicios llegan por interfaces. En el límite del negocio, entregar el pan al mostrador es un intercambio interno. El próximo capítulo pregunta qué ocurre cuando el negocio pierde a sus clientes habituales de paso.',
    ],
    flowTitle: 'La célula de producción',
    flow: [
      ['Entradas', 'Plan de hornadas, cantidades, plazos, ingredientes y servicios'],
      ['Dentro de producción', 'El equipo prepara, hornea, comprueba y etiqueta cada hornada'],
      ['Salidas', 'Pan aceptado en las cantidades prometidas en el mostrador a la hora de abrir'],
    ],
    businessTitle: 'Entregas dentro del negocio',
    business: [
      ['Toma de pedidos', 'Envía cantidades y plazos a producción.'],
      ['Abastecimiento', 'Deja disponibles los ingredientes antes de la preparación.'],
      ['Producción', 'Entrega pan etiquetado al mostrador a la hora de abrir.'],
      ['Mostrador', 'Atiende a clientes e informa de ventas y sobrantes para el siguiente plan.'],
    ],
    trials: [
      ['Entra un panadero igual de hábil, pero sin lista de pedidos ni horas de recogida', 'El equipo conserva la Capacidad de hornear. Falló el Protocolo de entrega y el panadero quedó sin el Mapa necesario para cumplir los pedidos.'],
      ['Una hornada falla el control de calidad y quedan ingredientes y tiempo de horno para sustituirla', 'La persona al frente del turno puede usar ese Margen para repetirla. La entrega se logra si la sustitución cumple los requisitos de calidad, cantidad y plazo.'],
      ['Todo el pan prometido pasa el control, pero las bandejas llegan después de abrir', 'Producción cumplió con la cantidad y la calidad. Incumplió el plazo en su interfaz de salida.'],
    ],
    pillars: [
      'Equipo de turno, batidoras, hornos, mesas y herramientas disponibles para producción.',
      'Recetas, planes de hornadas, cantidades, horas de recogida y registros de ingredientes.',
      'El relevo transmite el plan y el trabajo en curso. Las bandejas se etiquetan y se entregan al mostrador.',
      'Quien dirige el turno fija prioridades y decide cómo responder a faltantes, retrasos y problemas de calidad.',
      'Cada hornada consume ingredientes, trabajo, energía del horno y tiempo.',
      'Las reservas de ingredientes, el tiempo de horno libre y el personal de respaldo amortiguan interrupciones.',
    ],
  },
  ar: {
    overview: [
      'يفتح المخبز في السابعة. على فريق الصباح أن يسلّم الأنواع الصحيحة من الخبز بالكميات الموعودة جاهزةً للبيع. وقد يعمل خبّاز آخر غدًا. تستمر خلية العمل إذا استطاعت تقديم الخدمة نفسها يومًا بعد يوم.',
      'ارسم الحدود حول الإنتاج. داخلها فريق المناوبة ومعدّاته والعمل من استلام خطة الدفعات إلى تسليم الصواني المعلّمة. استلام الطلبات والبيع وظيفتان منفصلتان. ويصل أثرهما إلى فريق الإنتاج عبر قائمة الطلبات والمواعيد وشروط قبول الصواني.',
      'كل خبّاز فرد مستمر له متطلّباته. وتعتمد خلية العمل على ما يقدّمه كل دور عبر واجهاته. ويمكن للخبّاز القادم أن يتّبع طريقة مختلفة إذا تسلّم الخطة الحالية وأُتيح له وقت كافٍ لتسليم الخبز الموعود.',
    ],
    application: [
      'انظر الآن من حدود نشاط المخبز ككل. يمكن وصف استلام الطلبات والتوريد والإنتاج وخدمة المنضدة بوصفها خلايا عمل متميّزة. وقد يتولّى شخص واحد أكثر من دور. يحدّد التقسيم العمل وعمليات التسليم بين الأدوار.',
      'تتبّع تأخّر تسليم الصباح إلى أول تبادل لم يلبِّ المطلوب. قد تظهر المشكلة عند المنضدة بعدما بدأت بوقت طويل قبل وصول الصواني.',
    ],
    formal: [
      'حدّد التزام الإنتاج لكل نوع من الخبز. يجب أن تتسلّم المنضدة على الأقل العدد الموعود من الأرغفة المطابقة لمعيار الجودة في الموعد المحدّد. والصينية المتأخّرة لا تلبّي شرط الوقت لتلك المناوبة. استمرار الخلية هو قدرتها المتكرّرة على الوفاء بهذا الالتزام.',
      'عند حدود خلية الإنتاج، يدخل الفريق والمعدّات المتاحة في السعة. وتصل قائمة الطلبات والمكوّنات وخدمات التشغيل عبر واجهات. وعند حدود النشاط ككل، يكون تسليم الخبز إلى المنضدة تبادلًا داخليًا. ويسأل الفصل التالي عمّا يحدث حين يفقد المخبز زبائنه المعتادين من المارّة.',
    ],
    flowTitle: 'خلية عمل الإنتاج',
    flow: [
      ['المدخلات', 'خطة الدفعات والكميات والمواعيد والمكوّنات وخدمات التشغيل'],
      ['داخل خلية الإنتاج', 'يحضّر الفريق كل دفعة ويخبزها ويفحصها ويضع عليها بطاقة'],
      ['المخرجات', 'خبز مطابق بالكميات الموعودة عند المنضدة بحلول موعد الافتتاح'],
    ],
    businessTitle: 'عمليات التسليم داخل المخبز',
    business: [
      ['استلام الطلبات', 'يرسل الكميات والمواعيد إلى الإنتاج.'],
      ['التوريد', 'يوفّر المكوّنات قبل التحضير.'],
      ['الإنتاج', 'يسلّم الخبز المعلّم إلى المنضدة في موعد الافتتاح.'],
      ['خدمة المنضدة', 'تخدم الزبائن وتبلّغ بالمبيعات والفائض لإعداد الخطة التالية.'],
    ],
    trials: [
      ['يصل خبّاز بالمهارة نفسها من دون قائمة الطلبات أو مواعيد الاستلام', 'لا يزال لدى الفريق سعة للخبز. ولكن بروتوكول التسليم أخفق، فافتقد الخبّاز الخريطة اللازمة للوفاء بالطلبات.'],
      ['تفشل دفعة في فحص الجودة وتبقى مكوّنات ووقت في الفرن لإعادتها', 'يمكن لمسؤول المناوبة استخدام هذا الهامش لإعداد بديل. وينجح التسليم إذا استوفى البديل شروط الجودة والكمية والوقت.'],
      ['تجتاز الأرغفة الموعودة الفحص لكن تصل الصواني بعد الافتتاح', 'حقّقت الخلية شروط الكمية والجودة. وفات موعد التسليم عند واجهة المخرجات.'],
    ],
    pillars: [
      'فريق المناوبة والخلاطات والأفران والطاولات والأدوات المتاحة للإنتاج.',
      'الوصفات وخطط الدفعات والكميات ومواعيد الاستلام وسجلات المكوّنات.',
      'ينقل تسليم المناوبة الخطة وحالة العمل الجاري. وتُعلّم الصواني وتُسلّم إلى المنضدة.',
      'يحدّد مسؤول المناوبة الأولويات ويقرّر كيف يواجه النقص والتأخير ومشكلات الجودة.',
      'تستهلك كل دفعة مكوّنات وعملًا وطاقة للفرن ووقتًا.',
      'تمتصّ المكوّنات الاحتياطية ووقت الفرن الحرّ والتغطية بموظفين مدرّبين أثر الاضطرابات.',
    ],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(bakeryLesson)) {
  locales[language].content ??= {};
  locales[language].content.bakery = {overview, application, formal};
}

function createBakeryFigure(language, depth) {
  const lesson = bakeryLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'bakery-figure';
  function makeFlow(items, productionBoundary = false) {
    const flow = make('div');
    flow.className = 'bakery-flow';
    for (const [index, [label, description]] of items.entries()) {
      const step = make('div');
      if (productionBoundary && index === 1) step.dataset.boundary = '';
      step.append(make('strong', label), make('span', description));
      flow.append(step);
    }
    return flow;
  }
  if (depth === 'overview') {
    const figure = make('figure');
    figure.append(make('figcaption', lesson.flowTitle), makeFlow(lesson.flow, true));
    section.append(figure);
  } else if (depth === 'application') {
    const figure = make('figure');
    const business = make('div');
    business.className = 'bakery-business';
    business.append(makeFlow(lesson.business));
    figure.append(make('figcaption', lesson.businessTitle), business);
    section.append(figure);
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
