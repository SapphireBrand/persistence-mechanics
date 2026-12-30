const balloonFormalText = {
  en: {
    title: 'Lifetime as a Capacity threshold',
    intro: 'Choose the property that must persist and the minimum functional Capacity it requires. For the balloon, the criterion is remaining intact and at least neutrally buoyant. For Bodie, it is sustaining a functioning year-round town.',
    quote: 'The declining coherence of a system can be modeled as a loss of functional capacity over time.',
    source: 'Kate Meyer · The Unified Principle of Collapse',
    decay: 'Kate gives C(t) = C₀ exp(−λt). Here C(t) denotes functional Capacity or coherence, C₀ is its starting value, and λ is a decay rate with units of inverse time. For this derivation, take λ to be constant and positive.',
    threshold: 'Let Cₘᵢₙ be the minimum required Capacity. Define lifetime as the first time Capacity falls below that threshold:',
    crossing: 'If C₀ > Cₘᵢₙ > 0, solving for the threshold crossing gives:',
    equality: 'The curve reaches equality at this time and falls below immediately afterward. This infimum definition therefore permits equality at the threshold, consistent with neutral buoyancy. If the initial Capacity is below the requirement, lifetime is zero.',
    implications: ['More initial Capacity increases the time available.', 'Slower decay extends lifetime.', 'A lower requirement can extend persistence in a reduced role.'],
    variableTitle: 'When the rate of loss changes',
    variable: 'Kate also describes cascading decay: one loss increases stress on what remains. If λ(t) is the instantaneous proportional loss rate, integrate it over the history:',
    variableNote: 'This is the time-varying-rate form of the differential equation dC/dt = −λ(t)C. It makes the distinction between a constant rate and an accumulating, changing rate explicit.',
    renewalTitle: 'Can renewal arrest the decline?',
    renewal: 'Bodie’s departures can reinforce one another: fewer residents mean fewer customers, fewer services, and more reason to leave. A replacement source of outside income could help build new functional Capacity. Represent that possibility with a renewal rate R(t):',
    extension: 'The renewal equation is our extension of the decay model. R has units of Capacity per unit time. Capacity grows when renewal exceeds loss, holds steady when they balance, and declines when renewal falls short.',
    limitsTitle: 'From the model to the examples',
    limits: 'For the balloon, permeation and buoyancy can determine a Capacity trajectory; exponential decay is an illustrative model until those physical assumptions justify it. For Bodie, the curve is conceptual. We have not measured a single Capacity variable, fitted λ, or established a historical threshold. The model explains a mechanism rather than predicting a date for the town’s end.',
    diagram: ['Illustrative trajectory', 'Functional Capacity', 'Time', 'Required Capacity', 'Threshold crossing'],
  },
  es: {
    title: 'La duración como umbral de capacidad',
    intro: 'Elige qué propiedad debe persistir y qué capacidad funcional mínima requiere. Para el globo, el criterio es permanecer intacto y con flotabilidad al menos neutra. Para Bodie, es mantener un pueblo habitable y funcional todo el año.',
    quote: 'The declining coherence of a system can be modeled as a loss of functional capacity over time.',
    source: 'Kate Meyer · The Unified Principle of Collapse',
    decay: 'Kate propone C(t) = C₀ exp(−λt). C(t) es la capacidad funcional o coherencia, C₀ su valor inicial y λ una tasa de decaimiento con unidades de tiempo inverso. En esta derivación, λ es constante y positiva.',
    threshold: 'Sea Cₘᵢₙ la capacidad mínima requerida. Definimos la duración como el primer momento en que la capacidad cae por debajo del umbral:',
    crossing: 'Si C₀ > Cₘᵢₙ > 0, el tiempo hasta alcanzar el umbral es:',
    equality: 'La curva alcanza la igualdad en ese instante y cae por debajo inmediatamente después. Esta definición mediante el ínfimo permite la igualdad, de acuerdo con la flotabilidad neutra. Si la capacidad inicial ya es insuficiente, la duración es cero.',
    implications: ['Más capacidad inicial da más tiempo.', 'Un decaimiento más lento prolonga la duración.', 'Un requisito menor puede permitir persistir con una función reducida.'],
    variableTitle: 'Cuando cambia la tasa de pérdida',
    variable: 'Kate también describe el decaimiento en cascada: una pérdida aumenta la presión sobre lo que queda. Si λ(t) es la tasa proporcional instantánea, se integra a lo largo de la historia:',
    variableNote: 'Esta es la solución con tasa variable de dC/dt = −λ(t)C. Distingue una tasa constante de una tasa que cambia a lo largo del tiempo.',
    renewalTitle: '¿Puede la renovación detener el declive?',
    renewal: 'Las salidas de Bodie pueden reforzarse: menos residentes significan menos clientes, menos servicios y más razones para marcharse. Otra fuente de ingresos externos podría ayudar a crear capacidad funcional. Representamos esa renovación mediante R(t):',
    extension: 'La ecuación de renovación es nuestra extensión del modelo. R tiene unidades de capacidad por unidad de tiempo. La capacidad crece si la renovación supera las pérdidas, se mantiene si las iguala y disminuye si es insuficiente.',
    limitsTitle: 'Del modelo a los ejemplos',
    limits: 'En el globo, la permeación y la flotabilidad pueden determinar la trayectoria de capacidad; el decaimiento exponencial es ilustrativo hasta justificarlo físicamente. En Bodie, la curva es conceptual. No hemos medido una capacidad única, ajustado λ ni establecido un umbral histórico. El modelo explica un mecanismo sin predecir una fecha de desaparición.',
    diagram: ['Trayectoria ilustrativa', 'Capacidad funcional', 'Tiempo', 'Capacidad requerida', 'Cruce del umbral'],
  },
  ar: {
    title: 'العمر بوصفه عبورًا لعتبة السعة',
    intro: 'حدّد الخاصية التي يجب أن تستمر والحد الأدنى من السعة الوظيفية الذي تتطلبه. معيار البالون هو أن يبقى سليمًا وبطفو متعادل على الأقل. ومعيار بودي هو استمرار بلدة عاملة ومأهولة طوال العام.',
    quote: 'The declining coherence of a system can be modeled as a loss of functional capacity over time.',
    source: 'Kate Meyer · The Unified Principle of Collapse',
    decay: 'تقدّم كيت العلاقة C(t) = C₀ exp(−λt). تمثّل C(t) السعة الوظيفية أو التماسك، وC₀ القيمة الابتدائية، وλ معدل اضمحلال بوحدة معكوس الزمن. نفترض في هذا الاشتقاق أن λ ثابت وموجب.',
    threshold: 'لتكن Cₘᵢₙ السعة الدنيا المطلوبة. نعرّف العمر بأنه أول وقت تنخفض فيه السعة تحت العتبة:',
    crossing: 'إذا كان C₀ > Cₘᵢₙ > 0، فإن زمن بلوغ العتبة هو:',
    equality: 'يبلغ المنحنى المساواة عند هذا الزمن ثم ينخفض تحتها مباشرة. لذا يسمح التعريف بالحد الأدنى بالمساواة عند العتبة، بما يتسق مع الطفو المتعادل. إذا كانت السعة الابتدائية أقل من المطلوب فالعمر يساوي صفرًا.',
    implications: ['زيادة السعة الابتدائية تتيح وقتًا أطول.', 'تباطؤ الاضمحلال يطيل العمر.', 'خفض المتطلبات قد يسمح باستمرار دور أصغر.'],
    variableTitle: 'عندما يتغير معدل الفقد',
    variable: 'تصف كيت أيضًا الاضمحلال المتسلسل، حيث يزيد الفقد الضغط على ما تبقى. إذا كانت λ(t) معدل الفقد النسبي اللحظي، فنكامله عبر الزمن:',
    variableNote: 'هذه صيغة المعدل المتغير لمعادلة dC/dt = −λ(t)C، وتوضح الفرق بين معدل ثابت ومعدل يتغير عبر الزمن.',
    renewalTitle: 'هل يوقف التجديد الانحسار؟',
    renewal: 'قد تعزز مغادرات بودي بعضها بعضًا: سكان أقل، ثم زبائن أقل وخدمات أقل وأسباب أكثر للمغادرة. يمكن لمصدر بديل للدخل الخارجي أن يساعد على بناء سعة وظيفية جديدة. نمثّل التجديد بالمعدل R(t):',
    extension: 'معادلة التجديد امتداد نقترحه لنموذج الاضمحلال. وحدة R هي السعة لكل وحدة زمن. تزداد السعة إذا تجاوز التجديد الفقد، وتثبت إذا تساويا، وتنخفض إذا كان التجديد أقل.',
    limitsTitle: 'من النموذج إلى الأمثلة',
    limits: 'يمكن للنفاذية والطفو تحديد مسار سعة البالون؛ ويظل الاضمحلال الأسي توضيحيًا حتى تبرره الافتراضات الفيزيائية. أما منحنى بودي فمفاهيمي. لم نقس متغيرًا موحدًا للسعة أو نلائم λ أو نحدد عتبة تاريخية. يشرح النموذج آلية دون توقع تاريخ نهاية البلدة.',
    diagram: ['مسار توضيحي', 'السعة الوظيفية', 'الزمن', 'السعة المطلوبة', 'عبور العتبة'],
  },
};

function createBalloonFormal(language) {
  const text = balloonFormalText[language];
  const make = (tag, value) => Object.assign(document.createElement(tag), {textContent: value});
  const root = document.createElement('section');
  root.className = 'tank-formal';
  const equation = markup => {
    const box = document.createElement('div');
    box.className = 'tank-equation';
    box.dir = 'ltr';
    box.innerHTML = '<math display="block"><mrow>' + markup + '</mrow></math>';
    return box;
  };
  const c = '<mi>C</mi><mo>(</mo><mi>t</mi><mo>)</mo>';
  const c0 = '<msub><mi>C</mi><mn>0</mn></msub>';
  const min = '<msub><mi>C</mi><mi>min</mi></msub>';
  const life = '<msub><mi>T</mi><mi>life</mi></msub>';
  const quote = make('blockquote', '');
  quote.lang = 'en';
  quote.dir = 'ltr';
  const citation = make('a', text.source);
  citation.href = 'sources/Persistence_Mechanics_Elaborated.pdf#page=79';
  quote.append(make('p', '“' + text.quote + '”'), citation);
  root.append(make('h2', text.title), make('p', text.intro), quote, make('p', text.decay),
    equation(c + '<mo>=</mo>' + c0 + '<msup><mi>e</mi><mrow><mo>−</mo><mi>λ</mi><mi>t</mi></mrow></msup>'),
    make('p', text.threshold),
    equation(life + '<mo>=</mo><mi>inf</mi><mo>{</mo><mi>t</mi><mo>≥</mo><mn>0</mn><mo>:</mo>' + c + '<mo>&lt;</mo>' + min + '<mo>}</mo>'),
    make('p', text.crossing),
    equation(life + '<mo>=</mo><mfrac><mn>1</mn><mi>λ</mi></mfrac><mi>ln</mi><mo>(</mo><mfrac>' + c0 + min + '</mfrac><mo>)</mo>'),
    make('p', text.equality));
  const list = document.createElement('ul');
  text.implications.forEach(item => list.append(make('li', item)));
  root.append(list);
  const figure = document.createElement('figure');
  figure.className = 'lifetime-figure';
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('viewBox', '0 0 460 260');
  svg.setAttribute('role', 'img');
  svg.setAttribute('aria-label', text.diagram.join(' · '));
  svg.setAttribute('direction', 'ltr');
  // Fixed illustrative curve C/C₀ = exp(−t), with threshold 0.3.
  let path = '';
  for (let i = 0; i <= 100; i++) {
    path += (i ? ' L ' : 'M ') + (55 + 365 * i / 100) + ' ' + (210 - 170 * Math.exp(-3 * i / 100));
  }
  const crossing = 55 + 365 * Math.log(1 / 0.3) / 3;
  svg.innerHTML = '<path d="M55 30 V210 H430" fill="none" stroke="#546462"/>' +
    '<path d="' + path + '" fill="none" stroke="#145e53" stroke-width="3"/>' +
    '<line x1="55" x2="430" y1="159" y2="159" stroke="#9c2b21" stroke-dasharray="5 4"/>' +
    '<line x1="' + crossing + '" x2="' + crossing + '" y1="159" y2="210" stroke="#546462" stroke-dasharray="3 4"/>' +
    '<circle cx="' + crossing + '" cy="159" r="4" fill="#9c2b21"/>';
  for (const [value, x, y] of [
    [text.diagram[1], 135, 20], [text.diagram[2], 245, 248],
    [text.diagram[3], 320, 150], [text.diagram[4], crossing, 230],
  ]) {
    const label = document.createElementNS(svg.namespaceURI, 'text');
    label.setAttribute('x', x);
    label.setAttribute('y', y);
    label.setAttribute('text-anchor', 'middle');
    label.setAttribute('fill', '#192a2b');
    label.setAttribute('font-size', '13');
    label.textContent = value;
    svg.append(label);
  }
  figure.append(svg, make('figcaption', text.diagram[0]));
  root.append(figure, make('h2', text.variableTitle), make('p', text.variable),
    equation(c + '<mo>=</mo>' + c0 + '<mi>exp</mi><mo>(</mo><mo>−</mo><msubsup><mo>∫</mo><mn>0</mn><mi>t</mi></msubsup><mi>λ</mi><mo>(</mo><mi>s</mi><mo>)</mo><mi>ds</mi><mo>)</mo>'),
    make('p', text.variableNote), make('h2', text.renewalTitle), make('p', text.renewal),
    equation('<mfrac><mrow><mi>dC</mi></mrow><mrow><mi>dt</mi></mrow></mfrac><mo>=</mo><mi>R</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>−</mo><mi>λ</mi><mo>(</mo><mi>t</mi><mo>)</mo>' + c),
    make('p', text.extension), make('h2', text.limitsTitle), make('p', text.limits));
  return root;
}
