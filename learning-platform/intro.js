const introTranslations = {
  en: {
    play: 'Play introduction', pause: 'Pause', replay: 'Replay', captions: 'Closed captions',
    entities: ['An atom', 'A person', 'A language'],
    persistence: 'They persist.', pillarsTitle: 'Six Pillars of Persistence',
    universe: 'See the universe in a new way.', begin: 'Let’s begin.', unavailable: 'Narration is unavailable.',
  },
  es: {
    play: 'Reproducir introducción', pause: 'Pausar', replay: 'Volver a reproducir', captions: 'Subtítulos para personas sordas',
    entities: ['Un átomo', 'Una persona', 'Una lengua'],
    persistence: 'Perduran.', pillarsTitle: 'Seis pilares de la persistencia',
    universe: 'Ve el universo de una manera nueva.', begin: 'Empecemos.', unavailable: 'La narración no está disponible.',
  },
  ar: {
    play: 'تشغيل المقدمة', pause: 'إيقاف مؤقت', replay: 'إعادة التشغيل', captions: 'التسميات التوضيحية',
    entities: ['ذرة', 'إنسان', 'لغة'],
    persistence: 'إنها تستمر.', pillarsTitle: 'ركائز الاستمرار الست',
    universe: 'انظر إلى الكون بطريقة جديدة.', begin: 'لنبدأ.', unavailable: 'السرد الصوتي غير متاح.',
  },
};

function createIntro(language) {
  const labels = introTranslations[language] ?? introTranslations.en;
  const recording = introAudio[language] ?? introAudio.en;
  const element = (tag, className, text = '') =>
    Object.assign(document.createElement(tag), {className, textContent: text});

  const intro = element('div', 'intro');
  const stage = element('div', 'intro-stage');
  const entities = element('div', 'intro-entities');
  for (const [index, name] of labels.entities.entries()) {
    const figure = element('div', 'intro-entity');
    const icon = element('div', 'intro-icon ' + ['atom', 'person', 'language-art'][index]);
    icon.setAttribute('aria-hidden', 'true');
    for (let part = 0; part < 3; part++) icon.append(element('i', ''));
    figure.append(icon, element('span', '', name));
    entities.append(figure);
  }

  const heading = element('p', 'intro-scene-title');
  const pillars = element('ul', 'intro-pillars');
  for (const label of pillarGlossary[language]) pillars.append(element('li', '', label));
  const caption = element('p', 'intro-caption');
  caption.hidden = true;
  stage.append(entities, heading, pillars, caption);

  const audio = document.createElement('audio');
  audio.src = recording.src;
  audio.preload = 'metadata';
  const control = element('button', 'intro-play', labels.play);
  control.type = 'button';
  const controls = element('div', 'intro-controls');
  const captionsButton = element('button', 'intro-play intro-cc', 'CC');
  captionsButton.type = 'button';
  captionsButton.setAttribute('aria-label', labels.captions);
  captionsButton.title = labels.captions;
  captionsButton.setAttribute('aria-pressed', 'false');
  captionsButton.addEventListener('click', () => {
    const enabled = captionsButton.getAttribute('aria-pressed') !== 'true';
    captionsButton.setAttribute('aria-pressed', String(enabled));
    caption.hidden = !enabled;
  });
  controls.append(control, captionsButton);
  intro.append(stage, audio, controls);

  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let frame = 0;
  let lastScene = -1;
  let lastCaption = '';
  function draw() {
    const time = audio.currentTime;
    const scene = recording.cues.findLastIndex(cue => cue.start <= time);
    const cue = recording.cues[scene];
    const captionText = cue && time < cue.end && (time > 0 || !audio.paused) ? cue.text : '';
    if (captionText !== lastCaption) {
      caption.textContent = captionText;
      lastCaption = captionText;
    }
    if (scene !== lastScene) {
      stage.dataset.scene = String(scene);
      heading.textContent = ['', labels.persistence, labels.pillarsTitle, labels.universe, labels.begin][scene] ?? '';
      lastScene = scene;
    }
    if (reducedMotion.matches) heading.textContent = labels.pillarsTitle;
    entities.hidden = !reducedMotion.matches && scene >= 2;
    pillars.hidden = !reducedMotion.matches && scene !== 2;
    stage.classList.toggle('playing', !audio.paused);
  }
  function tick() {
    draw();
    if (!audio.paused && !audio.ended) frame = requestAnimationFrame(tick);
  }
  audio.addEventListener('play', () => {
    control.textContent = labels.pause;
    cancelAnimationFrame(frame);
    tick();
  });
  for (const event of ['pause', 'ended']) {
    audio.addEventListener(event, () => {
      cancelAnimationFrame(frame);
      control.textContent = audio.ended ? labels.replay : labels.play;
      draw();
    });
  }
  audio.addEventListener('error', () => {
    control.textContent = labels.unavailable;
    control.disabled = true;
  });
  control.addEventListener('click', async () => {
    if (!audio.paused) return audio.pause();
    if (audio.ended) audio.currentTime = 0;
    try { await audio.play(); }
    catch {
      control.textContent = labels.unavailable;
    }
  });
  const motionChanged = () => { lastScene = -1; draw(); };
  reducedMotion.addEventListener('change', motionChanged);
  draw();
  return {
    node: intro,
    dispose() {
      audio.pause();
      cancelAnimationFrame(frame);
      reducedMotion.removeEventListener('change', motionChanged);
    },
  };
}
