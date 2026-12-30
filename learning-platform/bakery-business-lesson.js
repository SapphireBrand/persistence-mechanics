const bakeryBusinessLesson = {
  en: {
    overview: [
      'Imagine a bakery on a commuter route. Every morning people pass the window, see the bread, and come in. The bakery has no dedicated way to find customers. It depends on a steady flow of people past the door.',
      'During a pandemic, commuter traffic dries up. The production work cell can still turn a batch plan and ingredients into bread, but fewer people buy it. What must persist at the business boundary is the exchange with paying customers and enough revenue to keep operating.',
      'The owner tries sending offers and taking preorders. This adds a job with defined inputs and outputs: reach customers, confirm their orders, and get quantities and pickup times to production and the counter. The owner can do it from a phone. It is a distinct work cell because it performs a distinct job for the business.',
    ],
    application: [
      'The new work cell can reach customers and still leave the business with a failing handoff. Find the first exchange that falls short in each case.',
    ],
    formal: [
      'Set two requirements at two boundaries. Production must deliver the right bread on time. The business must serve paying customers and bring in enough money to sustain its operations. Cash at the end of a period equals starting cash plus money received minus payments made. Cash Margin can bridge a temporary shortfall while the new channel takes shape.',
      'The preorder interface has its own timing requirement. Confirmed quantities and pickup times must reach production before it fixes the batch plan, unless the plan has room for later changes. The counter also needs pickup details and labeled orders. All three exchanges must work together for a preorder to become a fulfilled sale.',
    ],
    phaseLabel: 'Business configuration',
    phases: ['Before the pandemic', 'When foot traffic dries up', 'With a preorder work cell'],
    boundary: 'Bakery business boundary',
    input: 'In',
    output: 'Out',
    stages: [
      {
        incoming: 'Passing commuters, walk-in orders, and payments.',
        outgoing: 'Bread handed to paying customers at the counter.',
        cells: [['Counter', 'Serves walk-ins.'], ['Owner', 'Uses sales and leftovers to plan the next batch.'], ['Production', 'Delivers bread to the counter.']],
        exchanges: ['Counter → owner: daily sales and leftovers.', 'Owner → production: batch quantities and opening time.'],
      },
      {
        incoming: 'Far fewer walk-in orders and payments.',
        outgoing: 'Fewer sales. Some bread may remain unsold.',
        cells: [['Counter', 'Can serve people who come in.'], ['Owner', 'Sees fewer sales and more leftovers.'], ['Production', 'Can still make the planned bread.']],
        exchanges: ['Counter sales show who bought at the shop. They reveal little about demand away from the storefront.'],
      },
      {
        incoming: 'Customer responses, preorder requests, and payments.',
        outgoing: 'Offers and ordering instructions, then bread at the agreed pickup times.',
        cells: [['Preorders', 'Reaches customers and confirms orders.'], ['Owner', 'Sets the menu, cutoffs, and limits.'], ['Production', 'Makes the confirmed orders.'], ['Pickup counter', 'Matches labeled orders to customers.']],
        added: 0,
        exchanges: ['Preorders → production: confirmed quantities and deadlines before planning closes.', 'Preorders → counter: pickup names and times.', 'Production → counter: labeled orders ready by pickup.'],
      },
    ],
    trials: [
      ['Customers order, but confirmations arrive after the morning batch plan is set', 'The bakery restored customer access. The handoff to production is late. An earlier cutoff or enough spare capacity to adjust the batch plan can help.'],
      ['Production delivers the right bread, but the counter lacks pickup names', 'Production met its output requirement. The pickup counter is missing part of its Map. The preorder work cell needs to pass along names and times.'],
      ['Orders arrive on time and sell, but the added work costs more than the sales bring in', 'The channel can work operationally while the business loses cash. Cash Margin buys time to change the offer, price, or workload.'],
    ],
    pillars: [
      'Crew and equipment can still make bread. The business adds the ability to reach customers and handle preorders.',
      'Counter sales show past walk-in demand. Confirmed preorders supply quantities and pickup times for planning.',
      'Publish offers, accept and confirm orders, pass them to production, then hand over labeled bread at pickup.',
      'The owner sets batch priorities, order cutoffs, and limits on what the business promises.',
      'Baking uses time, labor, materials, and energy. Reaching customers and processing orders add work.',
      'Cash reserves and flexibility in shifts and batch sizes buy time to adapt.',
    ],
  },
  es: {
    overview: [
      'Imagina una panadería en una ruta de viajeros. Cada mañana pasan personas ante el escaparate, ven el pan y entran. La panadería carece de un medio propio para buscar clientes y depende de un flujo constante de gente ante la puerta.',
      'Durante una pandemia, cae el tránsito de viajeros. Producción aún puede convertir el plan y los ingredientes en pan, pero menos personas lo compran. En el límite del negocio deben mantenerse el intercambio con clientes que pagan y los ingresos suficientes para seguir operando.',
      'La persona dueña del negocio prueba enviar ofertas y tomar pedidos por adelantado. Esto añade un trabajo con entradas y salidas definidas: llegar a clientes, confirmar pedidos y comunicar cantidades y horas de recogida a producción y al mostrador. Puede hacerlo desde un teléfono. Es una célula de trabajo distinta porque cumple una función propia.',
    ],
    application: ['La nueva célula puede llegar a los clientes y aun así fallar una entrega dentro del negocio. Encuentra el primer intercambio insuficiente en cada caso.'],
    formal: [
      'Define dos requisitos en dos límites. Producción debe entregar el pan adecuado a tiempo. El negocio debe atender a clientes que pagan e ingresar lo suficiente para seguir operando. El efectivo al final de un período es el efectivo inicial más los cobros menos los pagos. El Margen de efectivo puede cubrir una carencia temporal mientras se desarrolla el nuevo canal.',
      'Los pedidos anticipados tienen su propio requisito de tiempo. Las cantidades confirmadas y las horas de recogida deben llegar a producción antes de cerrar el plan, salvo que haya espacio para cambios posteriores. El mostrador también necesita los datos de recogida y los pedidos etiquetados. Los tres intercambios deben encajar para completar la venta.',
    ],
    phaseLabel: 'Organización del negocio',
    phases: ['Antes de la pandemia', 'Cuando cae el tránsito peatonal', 'Con una célula de pedidos anticipados'],
    boundary: 'Límite del negocio',
    input: 'Entradas',
    output: 'Salidas',
    stages: [
      {
        incoming: 'Viajeros de paso, pedidos de mostrador y pagos.',
        outgoing: 'Pan entregado a clientes que pagan en el mostrador.',
        cells: [['Mostrador', 'Atiende a quienes entran.'], ['Dueño', 'Usa ventas y sobrantes para planificar.'], ['Producción', 'Entrega el pan al mostrador.']],
        exchanges: ['Del mostrador al dueño: ventas y sobrantes diarios.', 'Del dueño a producción: cantidades y hora de apertura.'],
      },
      {
        incoming: 'Muchos menos pedidos de mostrador y pagos.',
        outgoing: 'Menos ventas. Puede quedar pan sin vender.',
        cells: [['Mostrador', 'Puede atender a quienes entran.'], ['Dueño', 'Ve menos ventas y más sobrantes.'], ['Producción', 'Aún puede hacer el pan previsto.']],
        exchanges: ['Las ventas indican quién compró en la tienda. Dicen poco sobre la demanda fuera de ella.'],
      },
      {
        incoming: 'Respuestas de clientes, pedidos anticipados y pagos.',
        outgoing: 'Ofertas e instrucciones para pedir, y pan a la hora pactada.',
        cells: [['Pedidos anticipados', 'Contacta con clientes y confirma pedidos.'], ['Dueño', 'Fija productos, plazos y límites.'], ['Producción', 'Prepara los pedidos confirmados.'], ['Mostrador de recogida', 'Entrega cada pedido etiquetado a su cliente.']],
        added: 0,
        exchanges: ['De pedidos a producción: cantidades y plazos confirmados antes de cerrar el plan.', 'De pedidos al mostrador: nombres y horas de recogida.', 'De producción al mostrador: pedidos etiquetados y listos a tiempo.'],
      },
    ],
    trials: [
      ['Los clientes piden pan, pero los pedidos se confirman después de cerrar el plan', 'El negocio recuperó el acceso a clientes. La entrega a producción llega tarde. Puede ayudar un plazo anterior o suficiente capacidad de reserva para ajustar el plan.'],
      ['Producción entrega el pan adecuado, pero el mostrador carece de nombres para la recogida', 'Producción cumplió sus requisitos de salida. Al mostrador le falta parte de su Mapa. La célula de pedidos debe enviar nombres y horas.'],
      ['Los pedidos llegan a tiempo y se venden, pero el trabajo añadido cuesta más que los ingresos', 'El canal puede funcionar mientras el negocio pierde efectivo. El Margen de efectivo da tiempo para cambiar la oferta, el precio o la carga de trabajo.'],
    ],
    pillars: [
      'El equipo y los medios aún pueden hacer pan. El negocio añade la capacidad de contactar con clientes y gestionar pedidos anticipados.',
      'Las ventas de mostrador muestran la demanda anterior. Los pedidos confirmados aportan cantidades y horas de recogida.',
      'Publicar ofertas, aceptar y confirmar pedidos, pasarlos a producción y entregar pan etiquetado en la recogida.',
      'La persona dueña fija prioridades, plazos de pedido y límites a lo que promete el negocio.',
      'Hornear consume tiempo, trabajo, materiales y energía. Contactar con clientes y gestionar pedidos añade trabajo.',
      'Las reservas de efectivo y la flexibilidad en turnos y hornadas dan tiempo para adaptarse.',
    ],
  },
  ar: {
    overview: [
      'تخيّل مخبزًا على طريق يسلكه الناس إلى أعمالهم. يمرّون كل صباح أمام واجهته ويرون الخبز فيدخلون. ولا يملك المخبز وسيلة مخصّصة للوصول إلى الزبائن، بل يعتمد على مرور الناس بانتظام أمام بابه.',
      'أثناء الجائحة تتراجع حركة المارّة. تستطيع خلية الإنتاج تحويل الخطة والمكوّنات إلى خبز كما كانت تفعل، لكن عدد المشترين يقلّ. وما ينبغي أن يستمر عند حدود النشاط هو التبادل مع زبائن يدفعون ثمن الخبز، مع إيراد يكفي لمواصلة العمل.',
      'يجرّب صاحب المخبز إرسال عروض وتلقّي طلبات مسبقة. يضيف ذلك وظيفة ذات مدخلات ومخرجات محدّدة: الوصول إلى الزبائن وتأكيد طلباتهم وإيصال الكميات ومواعيد الاستلام إلى الإنتاج والمنضدة. ويمكنه القيام بها من هاتفه. وهي خلية عمل متميّزة لأنها تؤدّي وظيفة خاصة بها.',
    ],
    application: ['قد تصل خلية العمل الجديدة إلى الزبائن بينما يتعطّل أحد التبادلات داخل النشاط. حدّد أوّل تبادل يقصر عن المطلوب في كل حالة.'],
    formal: [
      'ضع شرطين عند حدّين مختلفين. يجب أن يسلّم الإنتاج الخبز المطلوب في موعده. ويجب أن يخدم النشاط زبائن يدفعون ويحصل على مال يكفي لمواصلة العمل. يساوي النقد في نهاية الفترة ما كان متاحًا في بدايتها مضافًا إليه المقبوض ومطروحًا منه المدفوع. ويتيح الهامش النقدي تغطية عجز مؤقت إلى أن تستقر القناة الجديدة.',
      'لواجهة الطلبات المسبقة شرط زمني. يجب أن تصل الكميات المؤكّدة ومواعيد الاستلام إلى الإنتاج قبل تثبيت خطة الدفعات، إلا إذا أتاحت الخطة تعديلات لاحقة. وتحتاج المنضدة أيضًا إلى بيانات الاستلام والطلبات المعلّمة. يجب أن تتوافق التبادلات الثلاثة كي يتحوّل الطلب إلى بيع مكتمل.',
    ],
    phaseLabel: 'تنظيم نشاط المخبز',
    phases: ['قبل الجائحة', 'عندما يقلّ عدد المارّة', 'مع خلية للطلبات المسبقة'],
    boundary: 'حدود نشاط المخبز',
    input: 'المدخلات',
    output: 'المخرجات',
    stages: [
      {
        incoming: 'مارّة وطلبات حضورية ومدفوعات.',
        outgoing: 'خبز يُسلّم إلى الزبائن الذين يدفعون عند المنضدة.',
        cells: [['المنضدة', 'تخدم من يدخل المخبز.'], ['صاحب المخبز', 'يخطّط باستخدام بيانات المبيعات والفائض.'], ['الإنتاج', 'يسلّم الخبز إلى المنضدة.']],
        exchanges: ['من المنضدة إلى صاحب المخبز: المبيعات والفائض يوميًا.', 'من صاحب المخبز إلى الإنتاج: الكميات وموعد الافتتاح.'],
      },
      {
        incoming: 'طلبات حضورية ومدفوعات أقلّ بكثير.',
        outgoing: 'مبيعات أقلّ، وقد يبقى بعض الخبز دون بيع.',
        cells: [['المنضدة', 'تستطيع خدمة من يدخل.'], ['صاحب المخبز', 'يرى مبيعات أقلّ وفائضًا أكبر.'], ['الإنتاج', 'لا يزال قادرًا على صنع الخبز المخطّط له.']],
        exchanges: ['تكشف المبيعات من اشترى في المتجر، لكنها لا تكشف الكثير عن الطلب خارج واجهته.'],
      },
      {
        incoming: 'ردود الزبائن والطلبات المسبقة والمدفوعات.',
        outgoing: 'العروض وتعليمات الطلب، ثم الخبز في مواعيد الاستلام المتّفق عليها.',
        cells: [['الطلبات المسبقة', 'تصل إلى الزبائن وتؤكّد طلباتهم.'], ['صاحب المخبز', 'يحدّد الأصناف والمواعيد والحدود.'], ['الإنتاج', 'يجهّز الطلبات المؤكّدة.'], ['منضدة الاستلام', 'تسلّم كلّ طلب معلّم إلى صاحبه.']],
        added: 0,
        exchanges: ['من الطلبات إلى الإنتاج: الكميات والمواعيد المؤكّدة قبل تثبيت الخطة.', 'من الطلبات إلى المنضدة: الأسماء ومواعيد الاستلام.', 'من الإنتاج إلى المنضدة: الطلبات المعلّمة جاهزة في موعدها.'],
      },
    ],
    trials: [
      ['يرسل الزبائن طلباتهم لكن التأكيد يصل بعد تثبيت خطة الصباح', 'استعاد المخبز وسيلة للوصول إلى الزبائن. لكن التسليم إلى الإنتاج متأخّر. قد يساعد تقديم موعد إغلاق الطلبات أو إتاحة سعة كافية لتعديل الخطة.'],
      ['يسلّم الإنتاج الخبز الصحيح لكن المنضدة لا تملك أسماء المستلمين', 'لبّى الإنتاج شرط مخرجاته. وتفتقد المنضدة جزءًا من خريطتها. على خلية الطلبات نقل الأسماء والمواعيد إليها.'],
      ['تصل الطلبات في وقتها وتباع، لكن كلفة العمل الإضافي تتجاوز الإيراد', 'قد تعمل القناة من حيث التنفيذ بينما يخسر النشاط النقد. ويتيح الهامش النقدي وقتًا لتعديل العرض أو السعر أو عبء العمل.'],
    ],
    pillars: [
      'لا يزال الفريق والمعدّات قادرين على صنع الخبز. ويضيف النشاط القدرة على الوصول إلى الزبائن وإدارة الطلبات المسبقة.',
      'تُظهر مبيعات المنضدة الطلب الحضوري السابق. وتوفّر الطلبات المؤكّدة الكميات ومواعيد الاستلام.',
      'نشر العروض وقبول الطلبات وتأكيدها وإحالتها إلى الإنتاج، ثم تسليم الخبز المعلّم عند الاستلام.',
      'يحدّد صاحب المخبز أولويات الدفعات ومواعيد إغلاق الطلبات وحدود ما يعد به.',
      'يستهلك الخَبز وقتًا وعملًا وموادّ وطاقة. ويضيف الوصول إلى الزبائن وإدارة الطلبات عملًا آخر.',
      'تمنح احتياطيات النقد ومرونة المناوبات وأحجام الدفعات وقتًا للتكيّف.',
    ],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(bakeryBusinessLesson)) {
  locales[language].content ??= {};
  locales[language].content['bakery-business'] = {overview, application, formal};
}

function createBakeryBusinessFigure(language, depth) {
  const lesson = bakeryBusinessLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'bakery-figure';
  if (depth === 'overview') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.phaseLabel);
    const select = make('select');
    lesson.phases.forEach((phase, index) => select.append(new Option(phase, String(index))));
    label.append(select);
    const view = make('div');
    view.setAttribute('aria-live', 'polite');
    function showStage() {
      const {incoming, outgoing, cells, exchanges, added} = lesson.stages[select.selectedIndex];
      const boundary = make('div');
      boundary.className = 'bakery-business';
      const flow = make('div');
      flow.className = 'bakery-flow';
      cells.forEach(([name, job], index) => {
        const unit = make('div');
        if (index === added) unit.dataset.added = '';
        unit.append(make('strong', name), make('span', job));
        flow.append(unit);
      });
      const handoffs = make('ul');
      handoffs.className = 'bakery-business-exchanges';
      handoffs.append(...exchanges.map(exchange => make('li', exchange)));
      boundary.append(make('strong', lesson.boundary), flow, handoffs);
      const input = make('div');
      input.append(make('strong', lesson.input), ' · ', incoming);
      const output = make('div');
      output.append(make('strong', lesson.output), ' · ', outgoing);
      view.replaceChildren(input, boundary, output);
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
    pillarGlossary[language].forEach((name, index) =>
      pillars.append(make('dt', name), make('dd', lesson.pillars[index])));
    section.append(pillars);
  }
  return section;
}
