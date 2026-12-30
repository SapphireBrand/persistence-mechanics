const tankEquations = {
  margin: '<mi>M</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>=</mo><mi>V</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>−</mo><msub><mi>V</mi><mi>min</mi></msub>',
  rate: '<mfrac><mrow><mi>d</mi><mi>M</mi></mrow><mrow><mi>d</mi><mi>t</mi></mrow></mfrac><mo>=</mo><mi>q</mi><mi>N</mi><mo>−</mo><mi>d</mi>',
  floor: '<msub><mi>t</mi><mi>floor</mi></msub><mo>=</mo><mfrac><msub><mi>M</mi><mn>0</mn></msub><mrow><mi>d</mi><mo>−</mo><mi>q</mi><mi>N</mi></mrow></mfrac><mo>,</mo><mspace width="1em"/><mi>d</mi><mo>></mo><mi>q</mi><mi>N</mi>',
  step: '<msub><mi>V</mi><mrow><mi>k</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><msub><mi>clip</mi><mrow><mo>[</mo><mn>0</mn><mo>,</mo><mn>100</mn><mo>]</mo></mrow></msub><mo>(</mo><msub><mi>V</mi><mi>k</mi></msub><mo>+</mo><mi>Δt</mi><mo>(</mo><mi>q</mi><msub><mi>N</mi><mi>k</mi></msub><mo>−</mo><msub><mi>d</mi><mi>k</mi></msub><mo>)</mo><mo>)</mo>',
  failure: '<msub><mi>p</mi><mi>fail</mi></msub><mo>=</mo><mn>1</mn><mo>−</mo><msup><mi>e</mi><mrow><mo>−</mo><mi>Δt</mi><mo>/</mo><mo>(</mo><mn>150</mn><mtext> h</mtext><mo>)</mo></mrow></msup>',
  availability: '<msub><mi>A</mi><mi>j</mi></msub><mo>=</mo><mfrac><mn>1</mn><mi>T</mi></mfrac><msubsup><mo>∫</mo><mn>0</mn><mi>T</mi></msubsup><msub><mn>𝟙</mn><mrow><mi>M</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>></mo><mn>0</mn></mrow></msub><mi>dt</mi>',
  score: '<mover><mi>A</mi><mo>^</mo></mover><mo>(</mo><mi>n</mi><mo>,</mo><mi>L</mi><mo>)</mo><mo>=</mo><mfrac><mn>1</mn><mn>12</mn></mfrac><munderover><mo>∑</mo><mrow><mi>j</mi><mo>=</mo><mn>1</mn></mrow><mn>12</mn></munderover><msub><mi>A</mi><mi>j</mi></msub><mo>≥</mo><mn>0.999</mn>',
  density: '<mi>D</mi><mo>=</mo><mi>c</mi><mi>K</mi><mi>f</mi>',
  action: '<msub><mi>S</mi><mi>Φ</mi></msub><mo>[</mo><mi>Γ</mi><mo>;</mo><mi>T</mi><mo>]</mo><mo>=</mo><msubsup><mo>∫</mo><mn>0</mn><mi>T</mi></msubsup><msub><mo>∫</mo><mrow><mi>Σ</mi><mo>(</mo><mi>t</mi><mo>)</mo></mrow></msub><mi>D</mi><mo>(</mo><mi>x</mi><mo>,</mo><mi>t</mi><mo>;</mo><mi>Γ</mi><mo>)</mo><mi>dμ</mi><mo>(</mo><mi>x</mi><mo>)</mo><mi>dt</mi>',
  pump: '<msub><mi>S</mi><mi>pump</mi></msub><mo>(</mo><mi>T</mi><mo>)</mo><mo>=</mo><msubsup><mo>∫</mo><mn>0</mn><mi>T</mi></msubsup><msub><mi>P</mi><mi>pump</mi></msub><mi>N</mi><mo>(</mo><mi>t</mi><mo>)</mo><mi>dt</mi>',
  survival: '<mfrac><mrow><mi>P</mi><mo>(</mo><msub><mi>Γ</mi><mn>2</mn></msub><mo>)</mo></mrow><mrow><mi>P</mi><mo>(</mo><msub><mi>Γ</mi><mn>1</mn></msub><mo>)</mo></mrow></mfrac><mo>=</mo><msup><mi>e</mi><mrow><mo>−</mo><mi>β</mi><mo>(</mo><msub><mi>S</mi><mi>Φ</mi></msub><mo>[</mo><msub><mi>Γ</mi><mn>2</mn></msub><mo>]</mo><mo>−</mo><msub><mi>S</mi><mi>Φ</mi></msub><mo>[</mo><msub><mi>Γ</mi><mn>1</mn></msub><mo>]</mo><mo>)</mo></mrow></msup>',
};

const tankFormalText = {
  en: {
    sections: [
      ['The service floor and the reserve',
        'The system boundary encloses the tank, pumps, sensor, and controller. Water and electricity enter at supply interfaces, and water leaves for the town. The model treats pressure as adequate when stored volume V(t) is strictly above 20 m³, the service floor Vₘᵢₙ.',
        '=margin',
        'M(t) is the signed water Margin. At zero, the service requirement is already unmet. The refill line L is a Governor setting. The installed pump count n contributes structural redundancy. Raising L can start replenishment sooner, while extra pumps can preserve inflow during a repair.',
        '@reserve'],
      ['The feedback loop',
        'The sensor reading is Map. The handoff of readings and commands is Protocol. The Governor calls for refill at or below L, continues calling until the tank is full, and commands all available pumps during that interval. The simulation assumes exact readings and immediate commands at each step.',
        'Between the empty and full limits, with N pumps running, pump rate q = 13 m³/h, and town draw d in m³/h, the balance is:',
        '=rate',
        'With positive starting Margin M₀ and a constant net deficit, the time to reach the floor is:',
        '=floor',
        'With 10 m³ of Margin and draw of 15 m³/h, one running pump leaves 5 hours before the floor is reached. With no pumps, the same water lasts 40 minutes. This assumes the draw and running pump count stay fixed.'],
      ['How the simulation scores a design',
        'Every Δt = 0.25 h, update the volume. The clip operation keeps it between 0 and 100 m³. The draw is sampled uniformly from 5 to 15 m³/h each hour and held constant for that hour.',
        '=step',
        'At each step, each available pump called to run is independently tested for failure. The model uses an exponential operating-time hazard with mean 150 h, discretized as the following step probability. A pump that fails is unavailable beginning with that step for 13 h. Idle pumps do not accrue operating time.',
        '=failure',
        'In trial j, the indicator equals one while pressure is adequate and zero otherwise. T is one million simulated hours. The solver counts fractional steps when the level crosses the service floor.',
        '=availability',
        'The design objective is to minimize n first, then L, while the average of the 12 trials meets the target:',
        '=score',
        'The score estimates availability for the assumed draw and failure processes. A worst-case guarantee would require a specified set of disturbances and a demonstration that the design meets its service requirement under each of them.',
        '@control'],
      ['Operational Action and the Selection Principle',
        'In the foundational paper, local operational cost rate density D is the product of cost per operation c, operations per update K, and update flux f (Eq. 2). Accumulating that density over the system footprint Σ(t) and time gives Operational Action for a history Γ (Eq. 4).',
        '=density', '=action',
        'If each running pump drew constant electrical power Pₚᵤₘₚ, its cumulative pumping energy would be one contribution to Operational Action. The game does not assign pump power or include energy in the score.',
        '=pump',
        'The paper’s Selection Principle compares the survival probabilities P(Γ) of two histories over the same interval under its independent-risk model, with a common β and consistently scaled action (Eq. 7).',
        '=survival',
        'Availability counts time in service. Operational Action accumulates cost. The survival ratio requires a risk model relating that cost to survival. The game calculates availability from the water balance and pump failures.',
        '@foundation'],
    ],
  },
  es: {
    sections: [
      ['El umbral de servicio y la reserva',
        'El límite del sistema abarca el depósito, las bombas, el sensor y el controlador. Entran agua y electricidad, y sale agua hacia el pueblo. La presión es adecuada cuando el volumen V(t) supera estrictamente los 20 m³, el umbral Vₘᵢₙ.',
        '=margin',
        'M(t) es el margen de agua con signo. En cero, el servicio ya es insuficiente. L es el nivel de recarga que usa el Gobernador. Las n bombas instaladas aportan redundancia estructural. Elevar L adelanta la recarga; añadir bombas permite conservar caudal durante una reparación.', '@reserve'],
      ['El bucle de realimentación',
        'La lectura del sensor es el Mapa. El Protocolo transmite lecturas y órdenes. El Gobernador pide recarga al llegar a L o bajar de ese nivel, y mantiene la orden hasta llenar el depósito. Activa todas las bombas disponibles. El modelo supone lecturas exactas y órdenes inmediatas en cada paso.',
        'Entre los límites de vacío y lleno, N bombas funcionan a q = 13 m³/h cada una y el pueblo consume d, en m³/h:',
        '=rate',
        'Con un margen inicial positivo M₀ y un déficit neto constante, el tiempo hasta el umbral es:',
        '=floor',
        'Con 10 m³ de margen y un consumo de 15 m³/h, una bomba permite mantener el servicio durante 5 horas hasta alcanzar el umbral. Sin bombas, el mismo margen dura 40 minutos, si el consumo y el número de bombas en marcha se mantienen constantes.'],
      ['Cómo se puntúa un diseño',
        'El volumen se actualiza cada Δt = 0,25 h y se limita al intervalo de 0 a 100 m³. Cada hora se elige un consumo uniforme entre 5 y 15 m³/h y se mantiene durante esa hora.',
        '=step',
        'En cada paso, cada bomba disponible con orden de marcha se somete a una prueba independiente de fallo. El riesgo exponencial en tiempo de funcionamiento tiene una media de 150 h y se discretiza según la siguiente probabilidad por paso. Una bomba que falla queda fuera de servicio 13 h desde ese paso. Las bombas paradas no acumulan tiempo de funcionamiento.',
        '=failure',
        'En el ensayo j, el indicador vale uno mientras la presión sea adecuada y cero en caso contrario. T equivale a un millón de horas simuladas. Si el nivel cruza el umbral durante un paso, se cuenta la fracción correspondiente.',
        '=availability',
        'El objetivo es minimizar primero n y luego L, sujeto a que el promedio de los 12 ensayos alcance el objetivo:',
        '=score',
        'La puntuación estima la disponibilidad bajo los supuestos de consumo y averías. Una garantía para el peor caso requeriría definir un conjunto de perturbaciones y demostrar el cumplimiento ante cada una.', '@control'],
      ['Acción Operacional y Principio de Selección',
        'En el artículo fundacional, la densidad local de la tasa de coste D es el producto del coste por operación c, las operaciones por actualización K y el flujo de actualizaciones f (ec. 2). Su integral sobre la extensión Σ(t) y el tiempo da la Acción Operacional de una trayectoria Γ (ec. 4).',
        '=density', '=action',
        'Si cada bomba activa consumiera una potencia eléctrica constante Pₚᵤₘₚ, la energía acumulada de bombeo sería una contribución a la Acción Operacional. El juego no asigna potencia ni la incluye en la puntuación.',
        '=pump',
        'El Principio de Selección compara las probabilidades de supervivencia P(Γ) de dos trayectorias en el mismo intervalo, conforme al modelo de riesgo independiente del artículo, con β común y una escala de acción coherente (ec. 7).',
        '=survival',
        'La disponibilidad mide el tiempo en servicio. La Acción Operacional acumula costes. El cociente de supervivencia requiere un modelo que relacione coste y riesgo. El juego calcula la disponibilidad a partir del balance de agua y los fallos de las bombas.', '@foundation'],
    ],
  },
  ar: {
    sections: [
      ['عتبة الخدمة والاحتياطي',
        'يضم حد النظام الخزان والمضخات والمستشعر ووحدة التحكّم. يدخل الماء والكهرباء عبر واجهات الإمداد، ويخرج الماء إلى البلدة. يكون الضغط كافيًا عندما يتجاوز الحجم V(t) عتبة الخدمة Vₘᵢₙ البالغة ٢٠ م³.',
        '=margin',
        'يمثّل M(t) هامش الماء بإشارته، وعند الصفر لا يتحقق شرط الخدمة. يمثّل L مستوى إعادة الملء الذي يستخدمه الضابط. يوفّر عدد المضخات المركّبة n احتياطًا بنيويًا. رفع L يقدّم موعد الملء، وزيادة عدد المضخات تتيح استمرار الضخ أثناء الإصلاح.', '@reserve'],
      ['حلقة التغذية الراجعة',
        'قراءة المستشعر هي الخريطة. ينقل البروتوكول القراءات والأوامر. يطلب الضابط إعادة الملء عند L أو دونه، ويواصل الطلب حتى يمتلئ الخزان، ويشغّل جميع المضخات المتاحة. يفترض النموذج قراءات دقيقة وأوامر فورية عند كل خطوة.',
        'بين حدّي الفراغ والامتلاء، تعمل N مضخات بتدفق q = 13 م³/ساعة لكل مضخة، ويبلغ استهلاك البلدة d بالمتر المكعب في الساعة:',
        '=rate',
        'إذا كان الهامش الابتدائي M₀ موجبًا والعجز الصافي ثابتًا، فإن الزمن اللازم لبلوغ العتبة هو:',
        '=floor',
        'عند هامش قدره ١٠ م³ واستهلاك ١٥ م³/ساعة، تستغرق مضخة واحدة ٥ ساعات حتى بلوغ العتبة. من دون ضخ يكفي الهامش نفسه ٤٠ دقيقة، بافتراض ثبات الاستهلاك وعدد المضخات العاملة.'],
      ['كيف تحسب المحاكاة نتيجة التصميم',
        'يُحدّث الحجم كل ربع ساعة، ويُحصر بين ٠ و١٠٠ م³. يُختار الاستهلاك كل ساعة من توزيع منتظم بين ٥ و١٥ م³/ساعة ويظل ثابتًا طوال تلك الساعة.',
        '=step',
        'في كل خطوة، يُختبر تعطل كل مضخة متاحة ومطلوب تشغيلها بصورة مستقلة. يعتمد النموذج خطرًا أسيًا بمتوسط ١٥٠ ساعة تشغيل ويحوّله إلى احتمال لكل خطوة. تُستبعد المضخة المتعطلة مدة ١٣ ساعة بدءًا من خطوة العطل. لا تُحتسب ساعات التوقف ضمن ساعات التشغيل.',
        '=failure',
        'في التجربة j، يساوي المؤشر واحدًا عندما يكون الضغط كافيًا وصفرًا فيما عدا ذلك. مدة T مليون ساعة محاكاة. تُحتسب أجزاء الخطوات عند عبور مستوى الخدمة.',
        '=availability',
        'الهدف هو تقليل n أولًا ثم L، بشرط أن يحقق متوسط التجارب الاثنتي عشرة الهدف:',
        '=score',
        'تقدّر النتيجة التوافر وفق افتراضات الاستهلاك والأعطال. يتطلب ضمان أسوأ الحالات تحديد مجموعة اضطرابات وإثبات تحقق شرط الخدمة في كل منها.', '@control'],
      ['الفعل التشغيلي ومبدأ الانتقاء',
        'في الورقة التأسيسية، كثافة معدل الكلفة التشغيلية المحلية D هي حاصل ضرب كلفة العملية c وعدد العمليات في كل تحديث K وتدفق التحديثات f (المعادلة ٢). يعطي تكاملها على نطاق النظام Σ(t) وعبر الزمن الفعل التشغيلي للمسار Γ (المعادلة ٤).',
        '=density', '=action',
        'إذا سحبت كل مضخة عاملة قدرة كهربائية ثابتة Pₚᵤₘₚ، فإن طاقة الضخ المتراكمة تمثل مساهمة في الفعل التشغيلي. لا تحدد المحاكاة قدرة المضخات ولا تحتسب الطاقة ضمن النتيجة.',
        '=pump',
        'يقارن مبدأ الانتقاء احتمالَي البقاء P(Γ) لمسارين خلال الفترة نفسها، وفق نموذج المخاطر المستقلة في الورقة ومع β مشترك ومقياس متسق للفعل (المعادلة ٧).',
        '=survival',
        'التوافر يقيس زمن بقاء الخدمة ضمن المطلوب. الفعل التشغيلي يراكم الكلفة. تتطلب نسبة البقاء نموذجًا يربط الكلفة بالخطر. تحسب المحاكاة التوافر من موازنة الماء وأعطال المضخات.', '@foundation'],
    ],
  },
};

function createTankFormal(language) {
  const root = document.createElement('div');
  root.className = 'tank-formal';
  const references = {
    reserve: ['Persistence_Mechanics_Elaborated.pdf#page=38', 'Kate Lenore Meyer · Persistence Mechanics, p. 38',
      'The Resilience Buffer (The Reserves) This is the energy held above the floor to absorb shocks.'],
    control: ['Persistence_Mechanics_Elaborated.pdf#page=119', 'Kate Lenore Meyer · Persistence Mechanics, pp. 119–120',
      'we design a system that guarantees persistence against the worst possible specific disturbance.'],
    foundation: ['Persistence_Mechanics.pdf#page=4', 'Kate Lenore Meyer · Persistence Mechanics: Architecture, Dynamics, and the Operational Action, §§ III–IV'],
  };
  const make = (tag, text) => Object.assign(document.createElement(tag), {textContent: text});
  for (const [title, ...body] of tankFormalText[language].sections) {
    const section = document.createElement('section');
    section.append(make('h2', title));
    for (const paragraph of body) {
      if (paragraph.startsWith('=')) {
        const formula = make('div', '');
        formula.className = 'tank-equation';
        formula.dir = 'ltr';
        // Only authored MathML from the equation catalog is inserted here.
        formula.innerHTML = '<math display="block"><mrow>' +
          tankEquations[paragraph.slice(1)] + '</mrow></math>';
        section.append(formula);
      } else if (paragraph.startsWith('@')) {
        const [path, title, quote] = references[paragraph.slice(1)];
        const source = Object.assign(make('a', title), {href: 'sources/' + path});
        const citation = make('cite', '');
        citation.lang = 'en';
        citation.dir = 'ltr';
        citation.append(source);
        if (quote) {
          const block = make('blockquote', '');
          block.lang = 'en';
          block.dir = 'ltr';
          block.append(make('p', quote), citation);
          section.append(block);
        } else {
          section.append(citation);
        }
      } else {
        section.append(make('p', paragraph));
      }
    }
    root.append(section);
  }
  return root;
}
