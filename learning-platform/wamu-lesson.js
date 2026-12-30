const exampleBankFunds = [12, 25];
const examplePayments = [8, 20];

const wamuLesson = {
  en: {
    overview: [
      'A bank run is a version of the water tank problem. Withdrawals are the draw. The bank has to meet payments as they come due with cash on hand or money it can raise fast enough.',
      'In September 2008, mortgage losses and an earlier wave of withdrawals had already put Washington Mutual Bank under pressure. After Lehman Brothers failed, WaMu lost a net $16.7 billion in deposits over eight business days. It still met the regulatory standards for a well-capitalized bank as it entered receivership. Its immediate problem was liquidity: it could no longer raise enough cash in time to meet its obligations.',
      'Regulators closed the bank on September 25, 2008. The FDIC transferred the banking operations to JPMorgan Chase, which assumed all deposits. WaMu failed as an independent bank. Customers’ deposit accounts continued under a new operator.',
    ],
    application: [
      'Compare two hypothetical banks with the same total assets and the same regulatory capital ratios. Bank A can make 12 units of cash available today. Bank B can make 25 available. Switch from an ordinary day to a run and see which can meet the payments due.',
      'On an ordinary day, the cash left after expected payments is liquidity Margin. During a run, withdrawals use that Margin. What matters is how much cash reaches the payment interface by the deadline.',
    ],
    formal: [
      'Set a payment deadline. From the start of the interval to that deadline, add cash on hand to cash that can actually arrive through asset sales or borrowing. Subtract cumulative payments due. Count each source once, and exclude proceeds that arrive too late. A positive balance is headroom at that deadline. A negative balance is a liquidity shortfall. Repeat the check at earlier deadlines as well.',
      'Regulatory capital measures resources available to absorb losses under a set of rules. Liquidity measures the ability to pay on time. The oversight review records that WaMu met the well-capitalized standards through receivership and warns that continued mortgage losses would have threatened its capital. Extra liquidity could have bought time during the run. The longer-term losses still had to be dealt with.',
      'The six pillars below describe the bank’s ability to make payments. The shortfall was a failure of usable funding under stress, even though the bank met the capital standard.',
    ],
    caption: 'What happened to the bank and its deposits',
    timeline: [
      ['September 15', 'A sharp deposit outflow begins.'],
      ['Over eight business days', '$16.7 billion in net deposit outflows.'],
      ['September 25', 'WaMu closes. JPMorgan Chase takes over the banking operations and assumes the deposits.'],
    ],
    choiceLabel: 'Payments due today',
    choices: ['Ordinary day', 'Withdrawal surge'],
    banks: ['Bank A', 'Bank B'],
    labels: ['Cash available today', 'Payments due today', 'Cash left', 'Cash shortfall'],
    outcomes: ['Both banks can pay. Bank B has more room to absorb a shock.', 'Bank A falls short. Bank B can pay on time.'],
    pillars: [
      'Cash on hand and the ability to raise cash in time through asset sales or borrowing.',
      'Account ledgers and liquidity forecasts show what is owed, when it is due, and which funds can arrive.',
      'Withdrawal and settlement procedures turn requests into payments.',
      'Treasury and risk management decide when to raise cash and which funding sources to use.',
      'Processing payments consumes labor and system resources. Replacement funding can carry interest and other costs.',
      'Usable liquidity beyond expected payments can absorb a surge in withdrawals.',
    ],
    sources: ['Office of Thrift Supervision · WaMu fact sheet', 'Treasury and FDIC inspectors general · Oversight review', 'FDIC · Transfer of the banking operations'],
  },
  es: {
    overview: [
      'Una corrida bancaria se parece al problema del depósito de agua. Los retiros son la salida. El banco tiene que pagar a tiempo, con efectivo disponible o dinero que pueda conseguir con suficiente rapidez.',
      'En septiembre de 2008, las pérdidas hipotecarias y una primera ola de retiros ya presionaban a Washington Mutual Bank. Tras la quiebra de Lehman Brothers, WaMu perdió 16.700 millones de dólares netos en depósitos en ocho días hábiles. Al entrar en administración judicial, aún cumplía los requisitos regulatorios de un banco bien capitalizado. El problema inmediato era de liquidez: ya no podía reunir a tiempo el efectivo necesario para cubrir sus obligaciones.',
      'Los reguladores cerraron el banco el 25 de septiembre de 2008. La FDIC transfirió la actividad bancaria a JPMorgan Chase, que asumió todos los depósitos. WaMu dejó de operar como banco independiente. Las cuentas de depósito continuaron con otro operador.',
    ],
    application: [
      'Compara dos bancos hipotéticos con los mismos activos totales y los mismos coeficientes regulatorios de capital. El banco A puede disponer hoy de 12 unidades de efectivo. El B puede disponer de 25. Cambia de un día normal a una oleada de retiros y observa cuál puede cubrir los pagos.',
      'En un día normal, el efectivo que queda tras cubrir los pagos previstos es Margen de liquidez. Durante una corrida, los retiros consumen ese Margen. Importa cuánto efectivo llega a la interfaz de pago antes del vencimiento.',
    ],
    formal: [
      'Fija un plazo de pago. Desde el inicio del intervalo hasta ese plazo, suma el efectivo disponible y el que realmente puede llegar por ventas de activos o préstamos. Resta los pagos acumulados que vencen. Cuenta cada fuente una vez y excluye lo que llegue tarde. Un saldo positivo es holgura. Uno negativo es un déficit de liquidez. Repite la comprobación en los plazos anteriores.',
      'El capital regulatorio mide los recursos disponibles para absorber pérdidas según ciertas reglas. La liquidez mide la capacidad de pagar a tiempo. La revisión registra que WaMu cumplió los criterios de buena capitalización hasta la intervención y advierte que más pérdidas hipotecarias habrían amenazado su capital. Más liquidez podría haber dado tiempo durante la corrida. Las pérdidas a largo plazo seguían pendientes.',
      'Los seis pilares describen la capacidad del banco para efectuar pagos. Escasearon los fondos utilizables bajo presión, aunque el banco cumplía el requisito de capital.',
    ],
    caption: 'Qué ocurrió con el banco y sus depósitos',
    timeline: [
      ['15 de septiembre', 'Comienza una fuerte salida de depósitos.'],
      ['En ocho días hábiles', 'Salen 16.700 millones de dólares netos en depósitos.'],
      ['25 de septiembre', 'WaMu cierra. JPMorgan Chase asume la actividad bancaria y los depósitos.'],
    ],
    choiceLabel: 'Pagos que vencen hoy',
    choices: ['Día normal', 'Oleada de retiros'],
    banks: ['Banco A', 'Banco B'],
    labels: ['Efectivo disponible hoy', 'Pagos de hoy', 'Efectivo restante', 'Déficit de efectivo'],
    outcomes: ['Ambos bancos pueden pagar. El B tiene más holgura para absorber un impacto.', 'Al banco A le falta efectivo. El banco B puede pagar a tiempo.'],
    pillars: [
      'Efectivo disponible y capacidad de conseguirlo a tiempo vendiendo activos o tomando préstamos.',
      'Los registros y las previsiones de liquidez muestran qué se debe, cuándo vence y qué fondos pueden llegar.',
      'Los procedimientos de retiro y liquidación convierten las solicitudes en pagos.',
      'Tesorería y gestión de riesgos deciden cuándo recaudar efectivo y qué fuentes usar.',
      'Procesar pagos exige trabajo y recursos. La financiación alternativa puede generar intereses y otros costes.',
      'La liquidez utilizable más allá de los pagos previstos absorbe una oleada de retiros.',
    ],
    sources: ['Oficina de Supervisión de Entidades de Ahorro · Ficha de WaMu', 'Inspectores generales del Tesoro y la FDIC · Revisión de la supervisión', 'FDIC · Transferencia de la actividad bancaria'],
  },
  ar: {
    overview: [
      'يشبه التهافت على سحب الودائع مسألة خزان الماء. تمثّل السحوبات ما يخرج من الخزان. وعلى البنك دفع ما يستحقّ في موعده بنقد حاضر أو مال يستطيع تدبيره بسرعة كافية.',
      'في سبتمبر ٢٠٠٨، كان بنك واشنطن ميوتشوال تحت ضغط خسائر الرهون وموجة سابقة من السحوبات. وبعد انهيار ليمان براذرز، خسر البنك صافي ١٦٫٧ مليار دولار من الودائع خلال ثمانية أيام عمل. وظلّ يستوفي المعايير الرقابية لكفاية رأس المال حين وُضع تحت الحراسة. وكانت المشكلة العاجلة في السيولة: لم يعد يستطيع تدبير نقد كافٍ في الوقت المناسب للوفاء بالتزاماته.',
      'أغلقت الجهات الرقابية البنك في ٢٥ سبتمبر ٢٠٠٨. ونقلت المؤسسة الفدرالية لتأمين الودائع عملياته المصرفية إلى جيه بي مورغان تشيس الذي تولّى جميع الودائع. توقّف واشنطن ميوتشوال بوصفه بنكًا مستقلًا، واستمرت حسابات الودائع لدى مشغّل جديد.',
    ],
    application: [
      'قارن بين مصرفين افتراضيين لهما الأصول الإجمالية نفسها والنسب الرقابية نفسها لرأس المال. يمكن للمصرف أ إتاحة ١٢ وحدة نقدية اليوم، وللمصرف ب إتاحة ٢٥ وحدة. انتقل من يوم عادي إلى موجة سحوبات لمعرفة من يستطيع سداد المستحقّات.',
      'في يوم عادي يمثّل النقد المتبقّي بعد المدفوعات المتوقّعة هامش السيولة. وتستهلك السحوبات ذلك الهامش أثناء التهافت. المهمّ هو مقدار النقد الذي يصل إلى واجهة الدفع قبل الموعد المحدّد.',
    ],
    formal: [
      'حدّد موعدًا للدفع. احسب النقد الحاضر وأضف ما يمكن تحصيله فعليًا من بيع الأصول أو الاقتراض قبل ذلك الموعد. اطرح مجموع المدفوعات المستحقّة، واحسب كلّ مصدر مرة واحدة واستبعد ما يصل متأخّرًا. الرصيد الموجب هامش متبقٍّ والسالب عجز في السيولة. كرّر الفحص لكل موعد سابق أيضًا.',
      'يقيس رأس المال الرقابي الموارد المتاحة لامتصاص الخسائر وفق قواعد محدّدة. وتقيس السيولة القدرة على الدفع في الموعد. وتذكر مراجعة الرقابة أن البنك ظلّ يستوفي معايير كفاية رأس المال حتى الحراسة، وتحذّر من أن استمرار خسائر الرهون كان سيهدّده. وكان من الممكن لسيولة إضافية أن تشتري وقتًا أثناء موجة السحوبات، مع بقاء الخسائر الأطول أجلًا بحاجة إلى معالجة.',
      'تصف الركائز الست قدرة المصرف على الدفع. قصرت الأموال القابلة للاستخدام تحت الضغط مع بقاء معيار رأس المال مستوفًى.',
    ],
    caption: 'ما حدث للبنك وودائعه',
    timeline: [
      ['١٥ سبتمبر', 'تبدأ موجة حادّة من سحب الودائع.'],
      ['خلال ثمانية أيام عمل', 'يبلغ صافي خروج الودائع ١٦٫٧ مليار دولار.'],
      ['٢٥ سبتمبر', 'يُغلق البنك ويتولّى جيه بي مورغان تشيس عملياته المصرفية والودائع.'],
    ],
    choiceLabel: 'المدفوعات المستحقّة اليوم',
    choices: ['يوم عادي', 'موجة سحوبات'],
    banks: ['المصرف أ', 'المصرف ب'],
    labels: ['النقد المتاح اليوم', 'المستحقّ اليوم', 'النقد المتبقّي', 'العجز النقدي'],
    outcomes: ['يستطيع المصرفان الدفع. وللمصرف ب متّسع أكبر لتحمّل الصدمة.', 'يعجز المصرف أ عن تغطية المدفوعات. ويستطيع المصرف ب الدفع في الموعد.'],
    pillars: [
      'النقد الحاضر والقدرة على تحصيل نقد في الوقت المناسب ببيع الأصول أو الاقتراض.',
      'تُظهر الدفاتر وتوقّعات السيولة ما يستحقّ ومتى يستحقّ وأيّ أموال يمكن توفيرها.',
      'تحوّل إجراءات السحب والتسوية الطلبات إلى مدفوعات.',
      'تحدّد الخزانة وإدارة المخاطر متى تُدبّر النقد وأيّ مصادر تمويل تستخدم.',
      'تستهلك معالجة المدفوعات عملًا وموارد، وقد يترتّب على التمويل البديل فوائد وكلف أخرى.',
      'تستوعب السيولة المتاحة فوق المدفوعات المتوقّعة موجةً من السحوبات.',
    ],
    sources: ['مكتب الرقابة على مؤسسات الادّخار · نبذة عن المصرف', 'المفتّشان العامّان للخزانة ومؤسسة تأمين الودائع · مراجعة الرقابة', 'المؤسسة الفدرالية لتأمين الودائع · نقل العمليات المصرفية'],
  },
};

for (const [language, {overview, application, formal}] of Object.entries(wamuLesson)) {
  locales[language].content ??= {};
  locales[language].content.wamu = {overview, application, formal};
}

function createWamuFigure(language, depth) {
  const lesson = wamuLesson[language];
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const section = make('div');
  section.className = 'wamu-figure';
  if (depth === 'overview') {
    const figure = make('figure');
    const timeline = make('ol');
    timeline.className = 'wamu-cards';
    for (const [date, event] of lesson.timeline) {
      const item = make('li');
      item.append(make('strong', date), make('span', event));
      timeline.append(item);
    }
    figure.append(make('figcaption', lesson.caption), timeline);
    section.append(figure);
  } else if (depth === 'application') {
    section.classList.add('lesson-comparison');
    const label = make('label', lesson.choiceLabel);
    const select = make('select');
    lesson.choices.forEach((name, index) => select.append(new Option(name, String(index))));
    label.append(select);
    const view = make('div');
    view.setAttribute('aria-live', 'polite');
    view.setAttribute('aria-atomic', 'true');
    const format = new Intl.NumberFormat(language).format;
    function showPayments() {
      const stage = select.selectedIndex;
      const due = examplePayments[stage];
      const banks = make('ul');
      banks.className = 'wamu-cards';
      exampleBankFunds.forEach((funds, index) => {
        const balance = funds - due;
        const card = make('li');
        if (balance < 0) card.dataset.shortfall = '';
        else card.dataset.covered = '';
        const balanceLabel = lesson.labels[balance < 0 ? 3 : 2];
        card.append(make('strong', lesson.banks[index]),
          make('span', lesson.labels[0] + ' · ' + format(funds)),
          make('span', lesson.labels[1] + ' · ' + format(due)),
          make('strong', balanceLabel + ' · ' + format(Math.abs(balance))));
        banks.append(card);
      });
      view.replaceChildren(banks, make('div', lesson.outcomes[stage]));
    }
    select.addEventListener('change', showPayments);
    showPayments();
    section.append(label, view);
  } else {
    const pillars = make('dl');
    pillarGlossary[language].forEach((pillar, index) =>
      pillars.append(make('dt', pillar), make('dd', lesson.pillars[index])));
    section.append(pillars);
    [
      'https://fcic-static.law.stanford.edu/cdn_media/fcic-docs/2008-09-28%20OTS%20Fact%20Sheet%20on%20Washington%20Mutual%20Bank.pdf#page=3',
      'https://oig.treasury.gov/system/files/Documents/10-002EV.pdf#page=39',
      'https://www.fdic.gov/resources/resolutions/bank-failures/in-brief/2008',
    ].forEach((href, index) => {
      const citation = make('p');
      citation.append(link(lesson.sources[index], href));
      section.append(citation);
    });
  }
  return section;
}
