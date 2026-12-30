const physicsPaperExcerpts = {
  vacuum: {
    prefix: 'vacuum-',
    number: 'I',
    file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_I_human.pdf',
    media: 'vacuum-paper-one',
    data: vacuumPaperOneData,
    overview: [
      ['other-constants', 'Additional empirical correspondences'],
      ['acknowledgments', 'Acknowledgments'],
      ['references', 'References'],
      ['appendix-a', 'Appendix A'],
      ['appendix-b', 'Appendix B'],
    ],
  },
  'standard-model-dynamics': {
    prefix: 'dynamics-',
    number: 'II',
    file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_II.pdf',
    media: 'dynamics-paper-two',
    data: dynamicsPaperTwoData,
    overview: [
      ['acknowledgments', 'Acknowledgments'],
      ['references', 'References'],
      ['appendix-b', 'Appendix B'],
    ],
  },
  'physical-constants': {
    prefix: 'constants-',
    number: 'III',
    file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_III.pdf',
    media: 'constants-paper-three',
    data: constantsPaperThreeData,
    overview: [
      ['acknowledgments', 'Acknowledgments'],
      ['references', 'References'],
      ['data-availability', 'Appendix C'],
    ],
  },
  'information-transfer': {
    prefix: 'flavor-',
    number: 'IV',
    file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_IV__Information_Transfer.pdf',
    media: 'flavor-paper-four',
    data: flavorPaperFourData,
    overview: [
      ['references', 'References'],
    ],
  },
  decay: {
    prefix: 'decay-',
    number: 'V',
    file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_V__Decay.pdf',
    media: 'decay-paper-five',
    data: decayPaperFiveData,
    overview: [
      ['decay-primer', 'Opening account of decay'],
      ['mass-note', 'Mass notes from Section X'],
      ['atomic-scale', 'Additional material on atomic length'],
      ['references', 'References'],
    ],
  },
  cosmos: {
    prefix: 'cosmos-',
    number: 'VI',
    file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_VI__Cosmos.pdf',
    media: 'cosmos-paper-six',
    data: cosmosPaperSixData,
    overview: [
      ['appendix-a', 'Appendix A'],
      ['references', 'References'],
    ],
  },
};

function createPhysicsPaperExcerpt(paper, groups, heading) {
  const root = document.createElement('section');
  root.className = 'vacuum-paper-excerpt';
  root.lang = 'en';
  root.dir = 'ltr';
  const make = (tag, text) => Object.assign(document.createElement(tag), {textContent: text});
  const svg = (tag, attributes) => {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, String(value));
    return node;
  };
  if (heading) root.append(make('h2', heading));
  const original = '../' + paper.file;
  const firstPage = paper.data[groups[0][0]][0][0];
  const source = make('p', '');
  source.append(link('Kate Lenore Meyer · Paper ' + paper.number + ' (original PDF)', original + '#page=' + firstPage));
  root.append(source);

  for (const [key, label] of groups) {
    if (label) root.append(make('h3', label));
    for (const [page, name, width, height, lines] of paper.data[key]) {
      const sheet = document.createElement('div');
      sheet.className = 'vacuum-paper-sheet';
      const wide = width > 300;
      if (wide) sheet.classList.add('vacuum-paper-wide');
      const image = document.createElement('img');
      image.src = 'media/' + paper.media + '/' + name + '.webp';
      image.alt = '';
      image.width = width;
      image.height = Math.round(height);
      image.loading = 'lazy';
      // Preserve the original typesetting and provide a selectable layer for the PDF text.
      const copy = svg('svg', {viewBox: '0 0 ' + width + ' ' + height, role: 'group'});
      for (const [x, y, length, size, text] of lines) {
        const line = svg('text', {x, y, 'font-size': Math.abs(size), textLength: length, lengthAdjust: 'spacingAndGlyphs'});
        line.textContent = text;
        copy.append(line);
      }
      sheet.append(image, copy);
      if (wide && page > 1) {
        const scroll = document.createElement('div');
        scroll.className = 'vacuum-paper-table-scroll';
        scroll.tabIndex = 0;
        scroll.setAttribute('role', 'region');
        const table = lines[0][4].match(/^Table [IVX]+\./)?.[0];
        scroll.setAttribute('aria-label', table ? table.slice(0, -1) : 'Original two-column excerpt');
        scroll.append(sheet);
        root.append(scroll);
      } else {
        root.append(sheet);
      }
    }
  }
  return root;
}
