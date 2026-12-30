const alternateRoutes = [
  [80, 60, 0],
  [80, 60, 25],
  [80, 60, 75],
];

const shippingLesson = {
  en: {
    overview: [
      'Follow a container from an origin terminal to someone waiting inland. Several organizations handle it along the way. The network persists if it keeps delivering cargo within usable time and condition limits as ships, crews, ports, and routes change.',
      'Each operator has its own six pillars. Shared container fittings let different operators handle the same box. At each handoff, the next operator also needs the right records and authorization to take it onward. The organizations can run their own operations as long as they meet those interface requirements.',
      'Widen the boundary to the global network and transfers between operators are internal. The service at that scale is accepting cargo at its origin and delivering it where and when the recipient can use it.',
    ],
    application: [
      'A major port closes. An alternate port can unload more containers, but its rail and truck links may already be full. Compare three versions of the alternate route. The figures are illustrative spare slots for standard containers, after existing commitments and within the delivery window.',
      'What matters is how many additional containers can finish the trip. Unloading boxes into a yard can free a ship and still leave the delivery service short of Margin.',
    ],
    formal: [
      'Set the contract first: the right container, the agreed destination and deadline, and a usable condition at delivery. At every handoff, specify the physical unit, the information and authority that travel with it, and the time the next operator needs it.',
      'For one serial route with interchangeable containers and compatible schedules, the smallest spare capacity on its required legs and transfers caps extra on-time deliveries. A queue, a missed connection, or a shared link can further reduce what is usable. Two routes that share a rail link draw on the same spare slots there.',
    ],
    caption: 'One container, several boundaries',
    incoming: 'Network input · Packed container, destination, booking, and documents',
    outgoing: 'Network output · Correct container delivered inland, on time and in usable condition',
    boundary: 'Global shipping network',
    legs: [
      ['Origin terminal', 'Hands off a load-ready container and manifest details.'],
      ['Ocean carrier', 'Brings the container to the destination terminal.'],
      ['Destination terminal', 'Discharges and identifies the box, then releases it for pickup when authorized.'],
      ['Inland carrier', 'Takes the released container to the agreed destination.'],
    ],
    choiceLabel: 'Alternate route',
    choices: ['Inland links full', 'Some inland slots open', 'Inland links have plenty of room'],
    slotLabels: ['Vessel slots', 'Terminal handling slots', 'Inland slots'],
    resultLabel: 'Extra containers deliverable on time',
    outcomes: [
      'The terminal can unload cargo, but no extra containers can complete the inland leg on time.',
      'The inland leg limits the route to 25 extra deliveries.',
      'The terminal now limits the route to 60 extra deliveries.',
    ],
    pillars: [
      'Ships, containers, crews, terminals, cranes, and inland transport within the network.',
      'Bookings, manifests, schedules, and tracking records describe what is moving, where it is, and where it must go.',
      'Shared physical interfaces, plus booking, release, and custody procedures, let different operators handle the same container.',
      'Carriers decide what to accept and reroute. Terminals allocate berths and handling slots. Authorities enforce entry and safety requirements.',
      'Each move takes fuel, labor, and equipment time. Diversions can add travel, transfers, and storage.',
      'Spare capacity that can carry additional cargo all the way to its destination within the delivery window.',
    ],
    sources: ['IMO · Safe transport of containers', 'UN Trade and Development · Port and inland transport links'],
  },
  es: {
    overview: [
      'Sigue un contenedor desde la terminal de origen hasta quien lo espera tierra adentro. Varias organizaciones lo manejan en el camino. La red perdura si sigue entregando carga a tiempo y en condiciones utilizables aunque cambien los buques, las tripulaciones, los puertos y las rutas.',
      'Cada operador tiene sus seis pilares. Los acoples comunes permiten que distintos operadores manejen la misma caja. En cada entrega, el operador siguiente también necesita los registros correctos y autorización para continuar. Cada organización puede gestionar su propio trabajo si cumple los requisitos de la interfaz.',
      'Al ampliar el límite a toda la red, los traspasos entre operadores son internos. El servicio a esa escala consiste en aceptar carga en su origen y entregarla donde y cuando pueda usarla el destinatario.',
    ],
    application: [
      'Cierra un puerto importante. Otro puede descargar más contenedores, pero sus enlaces ferroviarios y por carretera quizá estén llenos. Compara tres versiones de la ruta alternativa. Las cifras son plazas adicionales ilustrativas para contenedores estándar, tras descontar los compromisos existentes y dentro del plazo de entrega.',
      'Lo que importa es cuántos contenedores adicionales pueden completar el trayecto. Descargar cajas en un patio puede liberar un buque y aun así dejar al servicio de entrega sin Margen suficiente.',
    ],
    formal: [
      'Define el compromiso: contenedor correcto, destino y plazo acordados, y estado utilizable al llegar. En cada traspaso, especifica la unidad física, la información y autorización que la acompañan y cuándo la necesita el siguiente operador.',
      'En una ruta en serie con contenedores intercambiables y horarios compatibles, la menor capacidad sobrante en sus tramos y transferencias limita las entregas adicionales a tiempo. Las colas, las conexiones perdidas y los tramos compartidos pueden reducir aún más lo utilizable. Dos rutas que comparten ferrocarril usan las mismas plazas de reserva.',
    ],
    caption: 'Un contenedor, varios límites',
    incoming: 'Entrada a la red · Contenedor cargado, destino, reserva y documentación',
    outgoing: 'Salida de la red · Contenedor correcto entregado tierra adentro, a tiempo y en buen estado',
    boundary: 'Red mundial de transporte',
    legs: [
      ['Terminal de origen', 'Entrega el contenedor listo para cargar y los datos del manifiesto.'],
      ['Naviera', 'Lleva el contenedor a la terminal de destino.'],
      ['Terminal de destino', 'Descarga e identifica la caja y la entrega para su recogida cuando recibe autorización.'],
      ['Transportista terrestre', 'Lleva el contenedor liberado al destino acordado.'],
    ],
    choiceLabel: 'Ruta alternativa',
    choices: ['Enlaces terrestres llenos', 'Algunas plazas disponibles tierra adentro', 'Plazas abundantes tierra adentro'],
    slotLabels: ['Plazas en el buque', 'Plazas de manejo en terminal', 'Plazas terrestres'],
    resultLabel: 'Contenedores adicionales que llegan a tiempo',
    outcomes: [
      'La terminal puede descargar, pero ningún contenedor adicional puede completar a tiempo el tramo terrestre.',
      'El tramo terrestre limita la ruta a 25 entregas adicionales.',
      'La terminal limita ahora la ruta a 60 entregas adicionales.',
    ],
    pillars: [
      'Buques, contenedores, tripulaciones, terminales, grúas y transporte terrestre dentro de la red.',
      'Reservas, manifiestos, horarios y registros de seguimiento describen qué se mueve, dónde está y adónde va.',
      'Las interfaces físicas comunes y los procedimientos de reserva, liberación y custodia permiten que distintos operadores manejen el mismo contenedor.',
      'Las navieras deciden qué aceptar y desviar. Las terminales asignan atraques y turnos. Las autoridades hacen cumplir las condiciones de entrada y seguridad.',
      'Cada traslado consume combustible, trabajo y tiempo de equipo. Los desvíos pueden añadir viaje, transbordos y almacenamiento.',
      'Capacidad sobrante que puede llevar carga adicional hasta el destino dentro del plazo de entrega.',
    ],
    sources: ['OMI · Transporte seguro de contenedores', 'ONU Comercio y Desarrollo · Conexiones de los puertos con el interior'],
  },
  ar: {
    overview: [
      'تتبّع حاوية من محطة المنشأ إلى شخص ينتظرها في الداخل. تتولّى جهات مختلفة مناولتها على طول الطريق. تستمر الشبكة إذا واصلت إيصال الشحنات في الوقت والحالة المناسبين رغم تبدّل السفن والأطقم والموانئ والمسارات.',
      'لكل مشغّل ركائزه الست. وتتيح تجهيزات الحاويات المشتركة لمشغّلين مختلفين مناولة الصندوق نفسه. وعند كل تسليم يحتاج المشغّل التالي أيضًا إلى السجلات الصحيحة والإذن بمتابعة النقل. ويمكن لكل جهة إدارة عملها ما دامت تلبّي متطلبات الواجهة.',
      'عند توسيع الحدود لتشمل الشبكة العالمية، تصبح عمليات التسليم بين المشغّلين تبادلات داخلية. والخدمة على هذا المقياس هي قبول الشحنة عند المنشأ وتسليمها حيث يستطيع المستلم استخدامها وفي الوقت المناسب.',
    ],
    application: [
      'يُغلق ميناء رئيسي. يستطيع ميناء بديل تفريغ مزيد من الحاويات، لكن طرقه وسككه الحديدية قد تكون مشغولة بالكامل. قارن ثلاث حالات للمسار البديل. الأرقام توضيحية وتمثّل أماكن إضافية لحاويات معيارية بعد احتساب الالتزامات القائمة وضمن مهلة التسليم.',
      'ما يهمّ هو عدد الحاويات الإضافية القادرة على إكمال الرحلة. وقد يحرّر التفريغ في الساحة سفينةً فيما يبقى هامش التسليم غير كافٍ.',
    ],
    formal: [
      'حدّد الالتزام أوّلًا: الحاوية الصحيحة والوجهة والموعد المتّفق عليهما والحالة المناسبة عند الوصول. ثم حدّد عند كل تسليم الوحدة المادية والمعلومات والإذن المصاحبين لها والوقت الذي يحتاجها فيه المشغّل التالي.',
      'في مسار متسلسل بحاويات متكافئة ومواعيد متوافقة، تحدّ أقلّ سعة فائضة على المقاطع والتسليمات اللازمة من عدد الشحنات الإضافية في الموعد. وقد تقلّل الطوابير والوصلات الفائتة والمقاطع المشتركة ما يتاح فعليًا. ويستخدم مساران يشتركان في خطّ سكك حديدية الأماكن الاحتياطية نفسها عليه.',
    ],
    caption: 'حاوية واحدة وعدّة حدود',
    incoming: 'مدخل الشبكة · حاوية معبّأة ووجهة وحجز ووثائق',
    outgoing: 'مخرج الشبكة · الحاوية الصحيحة في الوجهة الداخلية في الموعد وبحالة مناسبة',
    boundary: 'شبكة الشحن العالمية',
    legs: [
      ['محطة المنشأ', 'تسلّم الحاوية جاهزة للتحميل مع بيانات بيان الشحنة.'],
      ['الناقل البحري', 'ينقل الحاوية إلى محطة الوجهة.'],
      ['محطة الوجهة', 'تفرّغ الحاوية وتحدّد هويتها وتسلّمها عند صدور الإذن.'],
      ['الناقل البرّي', 'ينقل الحاوية المفرج عنها إلى الوجهة المتّفق عليها.'],
    ],
    choiceLabel: 'المسار البديل',
    choices: ['الوصلات البرّية مشغولة بالكامل', 'تتوفّر بعض الأماكن البرّية', 'أماكن برّية كثيرة متاحة'],
    slotLabels: ['أماكن السفينة', 'أماكن المناولة في المحطة', 'الأماكن البرّية'],
    resultLabel: 'حاويات إضافية يمكن تسليمها في الموعد',
    outcomes: [
      'تستطيع المحطة التفريغ، لكن لا يمكن لأيّ حاوية إضافية إكمال الجزء البرّي في الموعد.',
      'يحدّ الجزء البرّي المسار بخمسٍ وعشرين عملية تسليم إضافية.',
      'تحدّ المحطة الآن المسار بستّين عملية تسليم إضافية.',
    ],
    pillars: [
      'السفن والحاويات والأطقم والمحطات والرافعات والنقل البرّي داخل الشبكة.',
      'تصف الحجوزات وبيانات الشحن والمواعيد وسجلات التتبّع ما يتحرّك وموقعه ووجهته.',
      'تتيح الواجهات المادية المشتركة وإجراءات الحجز والإفراج والعهدة لمشغّلين مختلفين مناولة الحاوية نفسها.',
      'تقرّر شركات الشحن ما تقبله وما تحوّله. وتوزّع المحطات الأرصفة ومواعيد المناولة. وتنفّذ السلطات شروط الدخول والسلامة.',
      'يستهلك كلّ نقل وقودًا وعملًا ووقتًا للمعدّات. وقد تضيف التحويلات سفرًا وعمليات نقل وتخزينًا.',
      'السعة الفائضة التي تتيح إيصال شحنات إضافية إلى وجهتها ضمن مهلة التسليم.',
    ],
    sources: ['المنظمة البحرية الدولية · النقل الآمن للحاويات', 'الأمم المتحدة للتجارة والتنمية · وصلات الموانئ بالنقل الداخلي'],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(shippingLesson)) {
  locales[language].content ??= {};
  locales[language].content['global-shipping'] = {overview, application, formal};
}

function createShippingFigure(language, depth) {
  const lesson = shippingLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make(depth === 'overview' ? 'figure' : 'div');
  section.className = 'shipping-figure';
  if (depth === 'overview') {
    const boundary = make('div');
    boundary.className = 'shipping-boundary';
    const route = make('ol');
    route.className = 'shipping-route';
    for (const [name, handoff] of lesson.legs) {
      const step = make('li');
      step.append(make('strong', name), make('span', handoff));
      route.append(step);
    }
    boundary.append(make('strong', lesson.boundary), route);
    section.append(make('figcaption', lesson.caption), make('div', lesson.incoming), boundary,
      make('div', lesson.outgoing));
  } else if (depth === 'application') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.choiceLabel);
    const select = make('select');
    lesson.choices.forEach((name, index) => select.append(new Option(name, String(index))));
    label.append(select);
    const result = make('div');
    result.setAttribute('aria-live', 'polite');
    result.setAttribute('aria-atomic', 'true');
    const slots = make('div');
    const limit = make('p');
    limit.className = 'shipping-result';
    const outcome = make('div');
    const format = new Intl.NumberFormat(language).format;
    function showRoute() {
      const index = select.selectedIndex;
      const available = alternateRoutes[index];
      slots.textContent = available.map((count, leg) => lesson.slotLabels[leg] + ' ' + format(count)).join(' · ');
      limit.textContent = lesson.resultLabel + ' · ' + format(Math.min(...available));
      outcome.textContent = lesson.outcomes[index];
    }
    select.addEventListener('change', showRoute);
    showRoute();
    result.append(slots, limit, outcome);
    section.append(label, result);
  } else {
    const pillars = make('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(make('dt', pillar), make('dd', lesson.pillars[index])));
    section.append(pillars);
    [
      'https://www.imo.org/en/mediacentre/hottopics/pages/container-default.aspx',
      'https://unctad.org/system/files/official-document/rmt2024_en.pdf',
    ].forEach((href, index) => {
      const citation = make('p');
      citation.append(link(lesson.sources[index], href));
      section.append(citation);
    });
  }
  return section;
}
