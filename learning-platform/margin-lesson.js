const marginLesson = {
  en: {
    caption: 'Adequate pressure during the two-hour outage',
    cases: [
      ['Start at 35 m³ · Margin of 15 m³', 'Reaches the required level at 90 minutes. The final 30 minutes are below it.'],
      ['Start at 50 m³ · Margin of 30 m³', 'Maintains adequate pressure for all two hours. Ends 10 m³ above the required level.'],
    ],
    overview: [
      'The pump stops. How long can the town keep its water pressure?',
      'In this model, the town has adequate pressure while the tank holds more than 20 m³. That line is the service floor. The water above it is the resilience buffer. Kate Meyer calls these the two faces of Margin: the floor you have to maintain and the reserve that absorbs a shock.',
      'Compare two identical 100 m³ tanks. Each serves a town drawing 10 m³ per hour. Neither pump can run for two hours. Only the starting water level differs. The larger reserve gives the second tank enough time for the pump to return.',
    ],
    application: [
      'In 1997, a fire at Aisin cut off Toyota’s main supply of a small brake valve needed for assembly. The remaining valves bought time while suppliers set up emergency production. Stock ran out before usable replacements arrived, and assembly stopped.',
      'The fire removed production Capacity. The missing Margin was enough usable inventory to bridge the gap. The valves correspond to the water above the pressure floor. The time to deliver substitutes corresponds to the time until the pump comes back.',
      'Could Toyota have kept assembling with the same stock? Yes, if a second source could deliver usable valves before stock ran out. Extra inventory buys more time. Faster replacement supply reduces the time you have to buy.',
    ],
    formal: [
      'Let V(t) be the water volume and Vₘᵢₙ = 20 m³ the service floor. The signed distance to that floor is M(t) = V(t) − Vₘᵢₙ. Service persists only while M(t) > 0. Filling the tank increases the reserve. The tank’s 100 m³ Capacity sets an upper bound on it.',
      'During a pump outage with constant draw d and no inflow, M(t) = M₀ − dt. The floor is reached after M₀ / d. To keep adequate pressure throughout an outage of duration T, including its end, require M₀ > dT. At 10 m³ per hour for two hours, exactly 20 m³ of starting reserve reaches the floor at the end. A strictly positive reserve requires more than 20 m³.',
      'The refill setting belongs to the Governor. It can help the tank enter the outage with more reserve. A working backup pump can reduce the net draw on the reserve. A faster pump that stays offline for the entire outage leaves the calculation unchanged.',
    ],
  },
  es: {
    caption: 'Presión adecuada durante las dos horas de avería',
    cases: [
      ['Inicio con 35 m³ · Margen de 15 m³', 'Alcanza el nivel requerido a los 90 minutos. Pasa los últimos 30 minutos por debajo.'],
      ['Inicio con 50 m³ · Margen de 30 m³', 'Mantiene la presión durante las dos horas. Termina 10 m³ por encima del nivel requerido.'],
    ],
    overview: [
      'La bomba se detiene. ¿Cuánto tiempo puede mantener el pueblo la presión del agua?',
      'En este modelo, la presión es adecuada mientras el depósito contiene más de 20 m³. Esa línea es el umbral de servicio. El agua que queda por encima es la reserva que absorbe una perturbación. Son las dos caras del Margen que distingue Kate Meyer: el nivel que hay que mantener y la reserva que da tiempo para responder.',
      'Compara dos depósitos idénticos de 100 m³. En cada caso, el pueblo consume 10 m³ por hora y la bomba queda fuera de servicio durante dos horas. Solo cambia el nivel inicial. La reserva mayor le da al segundo depósito tiempo suficiente hasta que vuelve la bomba.',
    ],
    application: [
      'En 1997, un incendio en Aisin interrumpió el suministro principal a Toyota de una pequeña válvula de freno necesaria para el montaje. Las válvulas disponibles dieron tiempo para que los proveedores prepararan producción de emergencia. Las existencias se agotaron antes de que llegaran repuestos utilizables y se detuvo el montaje.',
      'El incendio redujo la Capacidad de producción. Faltó Margen de inventario para cubrir el intervalo. Las válvulas equivalen al agua por encima del umbral. El tiempo hasta recibir repuestos equivale al tiempo hasta que vuelve la bomba.',
      '¿Podría Toyota haber seguido montando vehículos con las mismas existencias? Sí, si otro proveedor hubiera entregado válvulas utilizables a tiempo. Más existencias dan más tiempo. Una reposición más rápida reduce el tiempo que hay que cubrir.',
    ],
    formal: [
      'Sea V(t) el volumen de agua y Vₘᵢₙ = 20 m³ el umbral de servicio. La distancia con signo al umbral es M(t) = V(t) − Vₘᵢₙ. El servicio se mantiene mientras M(t) > 0. Llenar el depósito aumenta la reserva. La Capacidad de 100 m³ pone un límite superior.',
      'Con un consumo constante d y sin entrada de agua durante la avería, M(t) = M₀ − dt. Se alcanza el umbral después de M₀ / d. Para mantener la presión durante un intervalo T, incluido el final, se requiere M₀ > dT. Con un consumo de 10 m³ por hora durante dos horas, una reserva inicial de 20 m³ llega justo al umbral. Para quedar por encima hace falta más.',
      'El ajuste de recarga pertenece al Gobernador. Puede ayudar a empezar la avería con más reserva. Una bomba de respaldo en funcionamiento puede reducir el consumo neto de la reserva. Una bomba más rápida que permanece apagada durante toda la avería deja intacto el cálculo.',
    ],
  },
  ar: {
    caption: 'الضغط الكافي خلال ساعتَي العطل',
    cases: [
      ['البداية عند ٣٥ م³ · هامش ١٥ م³', 'يبلغ المستوى المطلوب بعد ٩٠ دقيقة، ويقضي آخر ٣٠ دقيقة دونه.'],
      ['البداية عند ٥٠ م³ · هامش ٣٠ م³', 'يحافظ على ضغط كافٍ طوال الساعتين وينتهي أعلى من المستوى المطلوب بـ١٠ م³.'],
    ],
    overview: [
      'تتوقّف المضخة. إلى متى تستطيع البلدة الحفاظ على ضغط المياه؟',
      'في هذا النموذج، يكفي الضغط ما دام الخزان يحتوي على أكثر من ٢٠ م³. هذا هو الحد الأدنى للخدمة. والمياه فوقه احتياطي يمتص الاضطراب. هذان هما وجها الهامش عند كيت ماير: الحد الذي يجب الحفاظ عليه والاحتياطي الذي يتيح وقتًا للاستجابة.',
      'قارن بين خزانين متماثلين سعة كل منهما ١٠٠ م³. تستهلك البلدة في كل حالة ١٠ م³ في الساعة، وتتعطّل كل مضخة ساعتين. الاختلاف الوحيد هو مستوى الماء عند البداية. يمنح الاحتياطي الأكبر الخزان الثاني وقتًا كافيًا حتى تعود المضخة إلى العمل.',
    ],
    application: [
      'في عام ١٩٩٧، قطع حريق في شركة آيسين إمداد تويوتا الرئيسي بصمام مكابح صغير يلزم لتجميع السيارات. أتاح المخزون وقتًا للمورّدين لإعداد إنتاج طارئ. نفدت الصمامات قبل وصول البدائل الصالحة للاستخدام فتوقّف التجميع.',
      'قلّل الحريق سعة الإنتاج. وكان هامش المخزون أقل مما يلزم لتغطية الفجوة. تقابل الصمامات المياه فوق الحد المطلوب، ويقابل انتظار وصول البدائل انتظار عودة المضخة.',
      'هل كان بإمكان تويوتا مواصلة التجميع بالمخزون نفسه؟ نعم، لو استطاع مصدر آخر إيصال الصمامات قبل نفادها. يمنح المخزون الإضافي وقتًا أطول، ويقلّل الإمداد البديل الأسرع الوقت الذي يجب تغطيته.',
    ],
    formal: [
      'ليكن V(t) حجم الماء، والحد الأدنى للخدمة Vₘᵢₙ يساوي ٢٠ م³. الفرق بينهما هو M(t) = V(t) − Vₘᵢₙ. تستمر الخدمة ما دام M(t) > 0. يزيد الملء الاحتياطي، وتحدّ سعة الخزان البالغة ١٠٠ م³ من أقصى احتياطي ممكن.',
      'عند الاستهلاك الثابت d وغياب التدفق الداخل، يكون M(t) = M₀ − dt. ويُبلَغ الحد بعد M₀ / d. وللحفاظ على الضغط طوال مدة العطل T بما فيها نهايتها، يلزم M₀ > dT. عند استهلاك ١٠ م³ في الساعة لساعتين، يصل احتياطي ابتدائي قدره ٢٠ م³ إلى الحد تمامًا. ويتطلّب البقاء فوقه احتياطيًا أكبر.',
      'إعداد إعادة الملء من عمل الضابط، وقد يساعد على بدء العطل باحتياطي أكبر. ويمكن لمضخة احتياطية تعمل أن تخفّض السحب الصافي من الاحتياطي. وتظل الحسبة كما هي إذا بقيت المضخة الأسرع متوقّفة طوال العطل.',
    ],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(marginLesson)) {
  locales[language].content ??= {};
  locales[language].content['pump-outage'] = {overview, application, formal};
}

function createMarginComparison(language) {
  const lesson = marginLesson[language];
  const figure = document.createElement('figure');
  figure.className = 'margin-comparison';
  const caption = document.createElement('figcaption');
  caption.textContent = lesson.caption;
  figure.append(caption);
  const floor = 20;
  const draw = 10;
  const outageHours = 2;
  for (const [index, startingVolume] of [35, 50].entries()) {
    const [label, description] = lesson.cases[index];
    const row = document.createElement('div');
    row.className = 'margin-case';
    const heading = document.createElement('strong');
    heading.textContent = label;
    const track = document.createElement('div');
    track.className = 'margin-track';
    track.setAttribute('aria-hidden', 'true');
    const served = document.createElement('div');
    served.className = 'margin-served';
    const fraction = Math.min(1, (startingVolume - floor) / (draw * outageHours));
    served.style.width = (100 * fraction) + '%';
    const shortfall = document.createElement('div');
    shortfall.className = 'margin-shortfall';
    track.append(served, shortfall);
    const result = document.createElement('span');
    result.textContent = description;
    row.append(heading, track, result);
    figure.append(row);
  }
  return figure;
}
