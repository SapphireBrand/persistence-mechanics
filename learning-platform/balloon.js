const balloonText = {
  en: {
    headings: ['Capacity: The Engine of Action', 'A sealed balloon stays aloft', 'The other pillars act passively', 'Toll: The Cost of Transition', 'The reserve diminishes', 'Capacity sustained it for an interval'],
    text: [
      'Helium disperses without containment. An empty Mylar envelope cannot stay aloft.',
      'The envelope contains helium. Together, they give the balloon the capacity to stay intact and at least neutrally buoyant.',
      'The physical organization preserves an inside distinct from the outside. The sealed seam joins the container, and the envelope constrains expansion.',
      'Filling took helium and work. Helium now permeates outward. Replacing it would require further resources and energy; this balloon has no replenishment mechanism.',
      'As helium escapes, the balloon loses lift. Margin is the lift above the minimum needed to stay aloft.',
      'The envelope remains, but the balloon can no longer stay aloft. It could contain its resources, but could not replenish them.',
    ],
    labels: ['Capacity · Mylar envelope and helium', 'Map · Inside ≠ outside', 'Protocol · Sealed seam', 'Governor · Envelope limits expansion', 'Toll · Helium and filling work', 'Margin · Lift above the required minimum'],
    gas: 'Helium', envelope: 'Mylar envelope', escaping: 'Helium permeates out', source: 'Kate Meyer · Pillar definitions, p. 5',
  },
  es: {
    headings: ['Capacidad: El motor de la acción', 'Un globo sellado se mantiene en el aire', 'Los otros pilares actúan pasivamente', 'Coste: El coste de la transición', 'La reserva disminuye', 'La capacidad lo sostuvo durante un tiempo'],
    text: [
      'El helio se dispersa sin un recipiente. Una envoltura vacía de Mylar no puede mantenerse en el aire.',
      'La envoltura contiene helio. Juntos dan al globo la capacidad de conservarse intacto y con flotabilidad al menos neutra.',
      'La organización física mantiene un interior distinto del exterior. La costura sellada une el recipiente y la envoltura limita su expansión.',
      'El llenado requirió helio y trabajo. Ahora el helio permea hacia fuera. Reponerlo exigiría más recursos y energía; este globo no tiene un mecanismo para hacerlo.',
      'Al perder helio, el globo pierde fuerza ascensional. El margen es la fuerza que supera el mínimo necesario para mantenerse en el aire.',
      'La envoltura permanece, pero el globo ya no se mantiene en el aire. Pudo contener sus recursos, pero no reponerlos.',
    ],
    labels: ['Capacidad · Envoltura de Mylar y helio', 'Mapa · Interior ≠ exterior', 'Protocolo · Costura sellada', 'Gobernador · La envoltura limita la expansión', 'Coste · Helio y trabajo de llenado', 'Margen · Fuerza ascensional sobre el mínimo'],
    gas: 'Helio', envelope: 'Envoltura de Mylar', escaping: 'El helio permea hacia fuera', source: 'Kate Meyer · Definiciones de los pilares, p. 5',
  },
  ar: {
    headings: ['السعة: محرّك الفعل', 'يبقى البالون المحكم في الهواء', 'تعمل الركائز الأخرى بصورة سلبية', 'الكلفة: كلفة الانتقال', 'يتناقص الاحتياطي', 'أبقت السعة البالون قائمًا فترة من الزمن'],
    text: [
      'يتشتت الهيليوم من دون وعاء. ولا يستطيع غلاف مايلر الفارغ البقاء في الهواء.',
      'يحتوي الغلاف على الهيليوم. ويوفران معًا قدرة البالون على البقاء سليمًا وبطفو متعادل على الأقل.',
      'يحافظ التنظيم المادي على داخل متميز عن الخارج. تصل الوصلة المحكمة أجزاء الوعاء ويحد الغلاف من التمدد.',
      'تطلّب الملء هيليوم وعملًا. والآن ينفذ الهيليوم إلى الخارج. يتطلب تعويضه موارد وطاقة إضافية؛ ولا يملك هذا البالون آلية للتعويض.',
      'مع فقد الهيليوم تقل قوة الرفع. الهامش هو قوة الرفع التي تزيد على الحد الأدنى اللازم للبقاء في الهواء.',
      'يبقى الغلاف، لكن البالون لم يعد قادرًا على البقاء في الهواء. استطاع احتواء موارده، لكنه لم يستطع تجديدها.',
    ],
    labels: ['السعة · غلاف مايلر والهيليوم', 'الخريطة · الداخل ≠ الخارج', 'البروتوكول · الوصلة المحكمة', 'الضابط · الغلاف يحد التمدد', 'الكلفة · الهيليوم وعمل الملء', 'الهامش · الرفع فوق الحد المطلوب'],
    gas: 'الهيليوم', envelope: 'غلاف مايلر', escaping: 'ينفذ الهيليوم إلى الخارج', source: 'كيت ماير · تعريفات الركائز، ص ٥',
  },
};

function createBalloonLesson(language) {
  const labels = balloonText[language];
  const make = (tag, className, text = '') =>
    Object.assign(document.createElement(tag), {className, textContent: text});
  const root = make('section', 'balloon-lesson');
  const stage = make('div', 'balloon-stage');
  stage.setAttribute('role', 'img');
  const gas = make('div', 'balloon-gas', labels.gas);
  const body = make('div', 'balloon-body');
  body.setAttribute('aria-hidden', 'true');
  const helium = make('div', 'balloon-contained-gas');
  for (let i = 0; i < 12; i++) {
    const dot = make('i', '');
    dot.style.left = (20 + (i % 4) * 19) + '%';
    dot.style.top = (20 + Math.floor(i / 4) * 23) + '%';
    helium.append(dot);
  }
  body.append(helium);
  const envelope = make('span', 'balloon-envelope-label', labels.envelope);
  const escape = make('span', 'balloon-escape-label', labels.escaping);
  stage.append(gas, body, envelope, escape);
  const heading = make('h2', 'balloon-heading');
  const explanation = make('p', '');
  const list = make('ul', 'balloon-labels');
  const callouts = labels.labels.map(label => make('li', '', label));
  list.append(...callouts);
  const quote = make('blockquote', 'balloon-quote');
  quote.lang = 'en';
  quote.dir = 'ltr';
  quote.append(make('p', '', '“The system must have a physical structure to harvest resources and perform work.”'));
  const source = make('a', '', labels.source);
  source.href = 'sources/Persistence_Mechanics_Elaborated.pdf#page=5';
  const reference = make('p', 'balloon-source');
  reference.append(source);
  const narrative = make('div', 'balloon-narrative');
  narrative.append(heading, explanation, list);
  const attribution = make('div', 'balloon-attribution');
  attribution.append(quote, reference);
  root.append(stage, narrative, attribution);

  const starts = [0, 6500, 13500, 22500, 31000, 41000];
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let elapsed = 0;
  let lastTime;
  let lastScene = -1;
  let frame;
  function paint(time) {
    const scene = starts.findLastIndex(start => start <= time);
    const scale = scene === 0 ? 0.4 : time < 6500 + 1800
      ? 0.4 + 0.6 * Math.min(1, (time - 6500) / 1800)
      : Math.max(0.46, 1 - Math.max(0, time - 22500) / 18500 * 0.54);
    const rise = time < 6500 ? 0 : time < 13500
      ? Math.min(1, (time - 6500) / 2500)
      : Math.max(0, 1 - Math.max(0, time - 31000) / 10000);
    stage.style.setProperty('--balloon-scale', scale);
    stage.style.setProperty('--balloon-rise', (rise * 100) + 'px');
    stage.dataset.scene = scene;
    if (scene !== lastScene) {
      heading.textContent = labels.headings[scene];
      explanation.textContent = labels.text[scene];
      stage.setAttribute('aria-label', labels.text[scene]);
      callouts.forEach((node, index) => {
        node.hidden = index > 0 && scene < (index < 4 ? 2 : index === 4 ? 3 : 4);
        node.classList.toggle('active', scene < 2 ? index === 0 : scene === 2 ? index > 0 && index < 4 : scene === 3 ? index === 4 : index === 5);
      });
      quote.hidden = scene !== 1;
      lastScene = scene;
    }
  }
  function tick(now) {
    if (lastTime !== undefined) elapsed += Math.min(100, now - lastTime);
    lastTime = now;
    paint(elapsed);
    if (elapsed < 41000) frame = requestAnimationFrame(tick);
  }
  function start() {
    cancelAnimationFrame(frame);
    lastTime = undefined;
    lastScene = -1;
    if (motion.matches) {
      paint(13500);
      heading.textContent = labels.headings[0];
      explanation.textContent = labels.text.join(' ');
      stage.setAttribute('aria-label', labels.text.join(' '));
      callouts.forEach(node => { node.hidden = false; });
      quote.hidden = false;
    } else frame = requestAnimationFrame(tick);
  }
  motion.addEventListener('change', start);
  paint(0);
  start();
  return {node: root, dispose() {
    cancelAnimationFrame(frame);
    motion.removeEventListener('change', start);
  }};
}
