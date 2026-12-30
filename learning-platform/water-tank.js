const tankLessons = {
  en: {
    opening: 'The town draws water all day. The tank keeps enough in reserve to maintain pressure.',
    definitions: [
      'The tank stores water. The pump replenishes it.',
      'The sensor gives the controller a reading of the water level.',
      'The sensor sends the reading. The controller sends a command to the pump.',
      'The controller starts the pump at the refill line and stops it when the tank is full.',
      'Refilling draws water from the supply and uses electricity.',
      'The water above the required level is the reserve that protects service.',
    ],
    marks: ['Full', 'Refill line', 'Required level'],
    events: ['Tank full. The controller stops the pump.', 'The town draws water. The reserve shrinks.',
      'At the refill line, the controller starts the pump.', 'The pump supplies more than the town draws. The reserve grows.'],
    controls: ['Level sensor', 'Control signal', 'Controller'],
    boundary: 'Water supply system', input: 'Water supply', power: 'Electric supply', draw: 'Water out to town', pump: 'Pump', on: 'On', off: 'Off',
  },
  es: {
    opening: 'El pueblo consume agua todo el día. El depósito mantiene una reserva suficiente para conservar la presión.',
    definitions: [
      'El depósito almacena agua. La bomba la repone.',
      'El sensor informa al controlador del nivel del agua.',
      'El sensor envía la lectura. El controlador envía una orden a la bomba.',
      'El controlador enciende la bomba al llegar a la línea de recarga y la apaga cuando el depósito se llena.',
      'Para recargar el depósito, la bomba toma agua del suministro y consume electricidad.',
      'El agua por encima del nivel requerido es la reserva que protege el servicio.',
    ],
    marks: ['Lleno', 'Línea de recarga', 'Nivel requerido'],
    events: ['Depósito lleno. El controlador apaga la bomba.', 'El pueblo consume agua. La reserva disminuye.',
      'En la línea de recarga, el controlador enciende la bomba.', 'La bomba aporta más agua de la que se consume. La reserva aumenta.'],
    controls: ['Sensor de nivel', 'Señal de control', 'Controlador'],
    boundary: 'Sistema de abastecimiento de agua', input: 'Suministro de agua', power: 'Suministro eléctrico', draw: 'Salida de agua al pueblo', pump: 'Bomba', on: 'Encendida', off: 'Apagada',
  },
  ar: {
    opening: 'تستهلك البلدة الماء طوال اليوم. ويحتفظ الخزان باحتياطي يكفي للحفاظ على الضغط.',
    definitions: [
      'يخزّن الخزان الماء، وتعوّض المضخة ما يُستهلك منه.',
      'يعطي المستشعر وحدة التحكّم قراءة لمستوى الماء.',
      'يرسل المستشعر القراءة، وترسل وحدة التحكّم أمرًا إلى المضخة.',
      'تُشغّل وحدة التحكّم المضخة عند خط إعادة الملء وتوقفها عندما يمتلئ الخزان.',
      'تسحب المضخة الماء من مصدر الإمداد وتستهلك الكهرباء لإعادة ملء الخزان.',
      'الماء فوق المستوى المطلوب هو الاحتياطي الذي يحافظ على الخدمة.',
    ],
    marks: ['ممتلئ', 'خط إعادة الملء', 'المستوى المطلوب'],
    events: ['امتلأ الخزان. توقف وحدة التحكّم المضخة.', 'تستهلك البلدة الماء فينخفض الاحتياطي.',
      'عند خط إعادة الملء، تُشغّل وحدة التحكّم المضخة.', 'تضخّ المضخة ماءً أكثر مما تستهلكه البلدة، فيزداد الاحتياطي.'],
    controls: ['مستشعر المستوى', 'إشارة التحكّم', 'وحدة التحكّم'],
    boundary: 'نظام إمداد المياه', input: 'إمداد المياه', power: 'إمداد الكهرباء', draw: 'خروج المياه إلى البلدة', pump: 'المضخة', on: 'تعمل', off: 'متوقفة',
  },
};

function createWaterTankLesson(language) {
  const lesson = tankLessons[language];
  const fullLevel = 100;
  const refillLevel = 46;
  const requiredLevel = 24;
  const names = pillarGlossary[language];
  const make = (tag, className, text = '') =>
    Object.assign(document.createElement(tag), {className, textContent: text});
  const root = make('section', 'tank-lesson');
  const diagram = make('div', 'tank-diagram');
  const schematic = make('div', 'tank-schematic');
  const system = make('div', 'tank-system');
  const boundaryLabel = make('strong', 'tank-boundary-label', lesson.boundary);
  const supplies = make('div', 'tank-supplies');
  const input = make('div', 'tank-interface tank-input', lesson.input);
  const power = make('div', 'tank-interface tank-input', lesson.power);
  supplies.append(input, power);
  const vessel = make('div', 'tank-vessel');
  vessel.style.setProperty('--refill-level', refillLevel + '%');
  vessel.style.setProperty('--required-level', requiredLevel + '%');
  const water = make('div', 'tank-water');
  const inflow = make('div', 'tank-inflow');
  const reserve = make('div', 'tank-reserve');
  reserve.append(make('span', '', names[5]));
  vessel.append(water, inflow, reserve);
  lesson.marks.forEach((label, index) => {
    const mark = make('div', 'tank-mark tank-mark-' + index);
    mark.append(make('span', '', label));
    vessel.append(mark);
  });
  const pump = make('div', 'tank-pump', lesson.pump);
  const town = make('div', 'tank-town', lesson.draw);
  const controlPath = make('div', 'tank-control-path');
  const components = lesson.controls.map(label => make('span', 'tank-component', label));
  controlPath.append(...components);
  system.append(boundaryLabel, controlPath, pump, vessel);
  schematic.append(supplies, system, town);
  const list = make('ol', 'tank-pillars');
  const cards = names.map((name, index) => {
    const card = make('li', 'tank-pillar');
    card.append(make('strong', '', name), make('span', '', lesson.definitions[index]));
    list.append(card);
    return card;
  });
  const status = make('p', 'tank-status');
  diagram.append(schematic, list);
  root.append(make('p', 'tank-opening', lesson.opening), diagram, status);

  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const revealInterval = 5500;

  const switchTime = 8400;
  const cycleTime = 15000;
  let elapsed = 0;
  let previousTime;
  let frame;

  function paint(level, pumping, revealed, focus, message) {
    schematic.style.setProperty('--water-level', level + '%');
    schematic.dataset.pumping = String(pumping);
    const pumpLabel = lesson.pump + ' · ' + (pumping ? lesson.on : lesson.off);
    if (pump.textContent !== pumpLabel) pump.textContent = pumpLabel;
    components.forEach((component, index) => {
      component.classList.toggle('tank-unrevealed', index + 1 >= revealed);
      component.classList.toggle('is-active', focus.includes(index + 1));
    });
    for (const supply of [input, power]) {
      supply.classList.toggle('tank-unrevealed', revealed < 5);
      supply.classList.toggle('is-charged', pumping);
    }
    cards.forEach((card, index) => {
      card.hidden = index >= revealed;
      card.classList.toggle('is-active', focus.includes(index) || (index === 4 && pumping));
    });
    reserve.hidden = revealed < 6;
    vessel.classList.toggle('is-active', focus.includes(0) || focus.includes(5));
    pump.classList.toggle('is-active', focus.includes(3) || focus.includes(4));
    if (status.textContent !== message) status.textContent = message;
  }

  function tick(now) {
    if (previousTime !== undefined) elapsed += Math.min(now - previousTime, 100);
    previousTime = now;
    const reveal = Math.floor(elapsed / revealInterval);
    if (reveal < cards.length) {
      paint(fullLevel, false, reveal + 1, [reveal], '');
    } else {
      const time = (elapsed - revealInterval * cards.length) % cycleTime;
      const pumping = time >= switchTime;
      const progress = pumping ? (time - switchTime) / (cycleTime - switchTime) : time / switchTime;
      const swing = (fullLevel - refillLevel) * progress;
      const level = pumping ? refillLevel + swing : fullLevel - swing;
      const phase = pumping ? (time < switchTime + 1800 ? 2 : 3) : (time < 1800 ? 0 : 1);
      const active = [[1, 2, 3], [5], [1, 2, 3], [4, 5]][phase];
      paint(level, pumping, cards.length, active, lesson.events[phase]);
    }
    frame = requestAnimationFrame(tick);
  }

  function start() {
    cancelAnimationFrame(frame);
    previousTime = undefined;
    if (motion.matches) {
      paint(fullLevel, false, cards.length, [], lesson.events[0]);
    } else {
      paint(fullLevel, false, 1, [0], '');
      frame = requestAnimationFrame(tick);
    }
  }
  motion.addEventListener('change', start);
  start();
  return {
    node: root,
    dispose() {
      cancelAnimationFrame(frame);
      motion.removeEventListener('change', start);
    },
  };
}
