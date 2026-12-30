const tankDesignText = {
  en: {
    assumptions: 'Simulation assumptions',
    brief: 'Goal: 99.9% adequate pressure. Use the fewest pumps, then the lowest refill line.',
    conditions: 'Fixed conditions: 100 m³ tank, pressure adequate above 20 m³, hourly draw of 5–15 m³/h (mean 10), and 13 m³/h per pump. Available pumps start together at the refill line and stop at full. Each pump fails independently after 150 running hours on average and takes 13 hours to repair.',
    pumps: 'Number of pumps', refill: 'Refill line (m³)', run: 'Run design', running: 'Simulating…',
    availability: 'Time with adequate pressure',
    pass: 'Meets target in this simulation', fail: 'Falls short in this simulation',
    chart: 'Excerpt from one simulation run · Water level during overlapping pump failures', failure: 'Selected failure starts at hour 12', pressure: 'Required level', hours: 'Hours', volume: 'Volume (m³)',
    note: 'Average of 12 repeatable trials, each one million simulated hours. The chart shows an excerpt from the first trial.',
    singleChart: 'Excerpt from one simulation run · Water level around a pump failure', unavailable: 'The simulation could not finish. Try running it again.',
  },
  es: {
    assumptions: 'Supuestos de la simulación',
    brief: 'Objetivo: presión adecuada el 99,9 % del tiempo. Minimiza primero las bombas y luego el nivel de recarga.',
    conditions: 'Condiciones fijas: depósito de 100 m³, presión adecuada por encima de 20 m³, consumo horario de 5 a 15 m³/h (media de 10) y caudal de 13 m³/h por bomba. Las bombas disponibles arrancan juntas al alcanzar el nivel de recarga y paran al llenarse el depósito. Cada bomba falla de forma independiente tras 150 horas de funcionamiento en promedio y tarda 13 horas en repararse.',
    pumps: 'Número de bombas', refill: 'Nivel de recarga (m³)', run: 'Simular diseño', running: 'Simulando…',
    availability: 'Tiempo con presión adecuada',
    pass: 'Cumple el objetivo en esta simulación', fail: 'No cumple el objetivo en esta simulación',
    chart: 'Fragmento de una simulación · Nivel de agua durante averías simultáneas', failure: 'La avería comienza a las 12 horas', pressure: 'Nivel requerido', hours: 'Horas', volume: 'Volumen (m³)',
    note: 'Promedio de 12 ensayos reproducibles de un millón de horas simuladas cada uno. El gráfico muestra un fragmento del primer ensayo.',
    singleChart: 'Fragmento de una simulación · Nivel de agua antes y después de una avería', unavailable: 'No se pudo completar la simulación. Vuelve a intentarlo.',
  },
  ar: {
    assumptions: 'افتراضات المحاكاة',
    brief: 'الهدف: ضغط كافٍ خلال ٩٩٫٩٪ من الوقت. قلّل عدد المضخات أولًا، ثم مستوى إعادة الملء.',
    conditions: 'الشروط الثابتة: خزان سعته ١٠٠ م³، وضغط كافٍ فوق ٢٠ م³، واستهلاك يتراوح كل ساعة بين ٥ و١٥ م³/ساعة (بمتوسط ١٠)، وتدفق ١٣ م³/ساعة لكل مضخة. تبدأ المضخات المتاحة معًا عند مستوى إعادة الملء وتتوقف عند امتلاء الخزان. تتعطل كل مضخة بصورة مستقلة بعد ١٥٠ ساعة تشغيل في المتوسط، ويستغرق إصلاحها ١٣ ساعة.',
    pumps: 'عدد المضخات', refill: 'مستوى إعادة الملء (م³)', run: 'محاكاة التصميم', running: 'جارٍ تشغيل المحاكاة…',
    availability: 'نسبة الوقت بضغط كافٍ',
    pass: 'يحقق الهدف في هذه المحاكاة', fail: 'لا يحقق الهدف في هذه المحاكاة',
    chart: 'مقطع من محاكاة واحدة · مستوى الماء عند تزامن أعطال المضخات', failure: 'يبدأ العطل عند الساعة ١٢', pressure: 'المستوى المطلوب', hours: 'الساعات', volume: 'الحجم (م³)',
    note: 'متوسط ١٢ تجربة قابلة للتكرار، تحاكي كل منها مليون ساعة. يعرض الرسم مقطعًا من التجربة الأولى.',
    singleChart: 'مقطع من محاكاة واحدة · مستوى الماء عند تعطل مضخة', unavailable: 'تعذر إكمال المحاكاة. حاول تشغيلها من جديد.',
  },
};

// Runs in a worker so long estimates do not block the book.
function simulateTankDesign({ count, refill }) {
  const trialCount = 12;
  const first = simulateTrial(0, true);
  let totalAvailability = first.availability;
  for (let seed = 1; seed < trialCount; seed++) {
    totalAvailability += simulateTrial(seed, false).availability;
  }
  return { ...first, availability: totalAvailability / trialCount };

  function simulateTrial(seed, captureTrace) {
    function random(seed) {
      return () => {
        seed ^= seed << 13;
        seed ^= seed >>> 17;
        seed ^= seed << 5;
        return (seed >>> 0) / 4294967296;
      };
    }
    const quarterHours = 4000000;
    const demand = random(94817 + seed * 22447);
    const pumps = Array.from({ length: count }, (_, index) => ({
      failure: random(37819 + 4019 * index + seed * 48973), repair: 0,
    }));
    const failureChance = 1 - Math.exp(-0.25 / 150);
    let volume = 100;
    let draw = 10;
    let calling = false;
    let below = 0;
    let sample = [];
    let sampleKind = 0;
    let sampleEnd = 0;
    const recent = new Float32Array(48);
    for (let step = 0; step < quarterHours; step++) {
      if (step % 4 === 0) draw = 5 + 10 * demand();
      if (volume <= refill) calling = true;
      if (volume >= 100) calling = false;
      let flow = 0;
      let failures = 0;
      for (const pump of pumps) {
        if (pump.repair > 0) {
          pump.repair--;
          failures++;
        } else if (calling && pump.failure() < failureChance) {
          pump.repair = 51;
          failures++;
        } else if (calling) {
          flow += 13;
        }
      }
      const rawEnd = volume + (flow - draw) / 4;
      if (volume <= 20 && rawEnd <= 20) below++;
      else if (volume < 20 || rawEnd < 20) {
        below += (20 - Math.min(volume, rawEnd)) / Math.abs(rawEnd - volume);
      }
      volume = Math.max(0, Math.min(100, rawEnd));
      const kind = failures > 1 ? 2 : failures;
      if (captureTrace && step >= recent.length && step < quarterHours - 144 && kind > sampleKind) {
        sampleKind = kind;
        sample = Array.from({ length: recent.length }, (_, index) => recent[(step + index) % recent.length]);
        sampleEnd = step + 144;
      }
      if (step < sampleEnd) sample.push(volume);
      if (captureTrace) recent[step % recent.length] = volume;
    }
    return { availability: 1 - below / quarterHours, sample, sampleKind };
  }
}

function createTankDesign(language) {
  const labels = tankDesignText[language];
  const make = (tag, className, text = '') =>
    Object.assign(document.createElement(tag), { className, textContent: text });
  const format = (value, digits) => new Intl.NumberFormat(language, {
    minimumFractionDigits: digits, maximumFractionDigits: digits,
  }).format(value);
  const root = make('section', 'tank-design');
  const form = make('form', 'tank-design-controls');
  function field(title, input) {
    const label = make('label', '', title);
    label.append(input);
    return label;
  }
  const count = make('select', '');
  for (const n of [1, 2, 3]) count.add(new Option(format(n, 0), String(n)));
  count.value = '1';
  const refill = make('input', '');
  Object.assign(refill, { type: 'number', min: '25', max: '90', step: '5', value: '40', required: true });
  const run = make('button', '', labels.run);
  run.type = 'submit';
  form.append(field(labels.pumps, count), field(labels.refill, refill), run);
  const status = make('p', 'tank-design-status');
  status.setAttribute('role', 'status');
  const results = make('div', 'tank-design-results');
  const assumptions = make('details', 'tank-design-note');
  assumptions.append(make('summary', '', labels.assumptions),
    make('p', '', labels.conditions), make('p', '', labels.note));
  root.append(make('p', '', labels.brief), form, status, results, assumptions);

  function plot(values, kind) {
    const figure = make('figure', 'tank-design-figure');
    const title = kind > 1 ? labels.chart : labels.singleChart;
    const caption = make('figcaption', '', title);
    const canvas = make('canvas', '');
    canvas.width = 660;
    canvas.height = 260;
    canvas.setAttribute('role', 'img');
    canvas.setAttribute('aria-label', title + ' · ' + labels.pressure + ' ' + format(20, 0) + ' m³');
    const ctx = canvas.getContext('2d');
    const x = hour => 54 + 574 * hour / 48;
    const y = level => 222 - 184 * level / 100;
    ctx.font = '15px system-ui';
    ctx.fillStyle = '#192a2b';
    ctx.textAlign = 'center';
    ctx.fillText(labels.volume, 75, 22);
    ctx.fillText(labels.hours, 340, 255);
    for (const level of [0, 20, 40, 60, 80, 100]) {
      ctx.fillText(format(level, 0), 32, y(level) + 5);
      ctx.strokeStyle = level === 20 ? '#9b3f22' : '#d7d0bf';
      ctx.lineWidth = level === 20 ? 2 : 1;
      ctx.setLineDash(level === 20 ? [5, 5] : []);
      ctx.beginPath();
      ctx.moveTo(x(0), y(level));
      ctx.lineTo(x(48), y(level));
      ctx.stroke();
    }
    for (const hour of [0, 12, 24, 36, 48]) {
      ctx.fillText(format(hour, 0), x(hour), 241);
    }
    ctx.setLineDash([3, 4]);
    ctx.strokeStyle = '#546462';
    ctx.beginPath();
    ctx.moveTo(x(12), y(100));
    ctx.lineTo(x(12), y(0));
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.strokeStyle = '#145e53';
    ctx.lineWidth = 3;
    ctx.beginPath();
    values.forEach((level, i) => i ? ctx.lineTo(x((i + 1) / 4), y(level)) : ctx.moveTo(x((i + 1) / 4), y(level)));
    ctx.stroke();
    figure.append(caption, canvas, make('p', 'tank-design-note', labels.pressure + ' · ' + format(20, 0) + ' m³ · ' + labels.failure));
    return figure;
  }

  let worker;
  let workerUrl;
  function stop() {
    worker?.terminate();
    worker = undefined;
    if (workerUrl) URL.revokeObjectURL(workerUrl);
    workerUrl = undefined;
  }
  function start(event) {
    event?.preventDefault();
    stop();
    results.replaceChildren();
    run.disabled = true;
    status.hidden = false;
    status.textContent = labels.running;
    const settings = { count: Number(count.value), refill: refill.valueAsNumber };
    function failed() {
      stop();
      run.disabled = false;
      status.textContent = labels.unavailable;
    }
    try {
      workerUrl = URL.createObjectURL(new Blob([
        'self.onmessage = event => self.postMessage((' + simulateTankDesign.toString() + ')(event.data));',
      ], { type: 'text/javascript' }));
      worker = new Worker(workerUrl);
      worker.onerror = failed;
      worker.onmessage = ({ data }) => {
        stop();
        run.disabled = false;
        const metrics = make('dl', 'tank-design-metrics');
        const percent = new Intl.NumberFormat(language, {
          style: 'percent', minimumFractionDigits: 4, maximumFractionDigits: 4,
        }).format(data.availability);
        const passed = data.availability >= 0.999;
        const result = passed ? 'pass' : 'fail';
        const metric = make('dd', '', percent);
        metric.dataset.result = result;
        metrics.append(make('dt', '', labels.availability), metric);
        metric.setAttribute('aria-label', percent + ' · ' + (passed ? labels.pass : labels.fail));
        status.textContent = '';
        status.hidden = true;
        results.append(metrics);
        if (data.sample.length) results.append(plot(data.sample, data.sampleKind));
      };
      worker.postMessage(settings);
    } catch { failed(); }
  }
  form.addEventListener('submit', start);
  start();
  return { node: root, dispose: stop };
}
