// Scelta dell'illustrazione su nomi reali in italiano, francese, inglese e spagnolo (engine/icon-rules.js).
import test from 'node:test';
import assert from 'node:assert/strict';
import { iconRule, FOOD_ICON_KEYS } from '../engine/icon-rules.js';
import { foodIcon } from '../engine/icons-food.js';

const CASES = [
  // FRANCESE: bevande
  ['Verre de Côtes-du-Rhône', 'Boissons', 'vino'], ['Calice di Côtes-du-Rhône', 'Bevande', 'vino'], ['Bordeaux rouge', 'Vins', 'vino'], ['Vin rouge (verre)', 'Boissons', 'vino'],
  ['Pichet de vin blanc', 'Boissons', 'vino-bianco'], ['Chablis', 'Vins blancs', 'vino-bianco'], ['Rosé de Provence', 'Vins', 'vino'], ['Coupe de champagne', 'Boissons', 'bollicine'], ['Crémant d\'Alsace', 'Vins', 'bollicine'],
  ['Eau minérale', 'Boissons', 'acqua'], ['Eau gazeuse 50 cl', 'Boissons', 'acqua'], ['Carafe d\'eau', 'Boissons', 'bicchiere-acqua'], ['Café', 'Boissons chaudes', 'caffe'], ['Café crème', 'Boissons chaudes', 'americano'], ['Café allongé', 'Boissons chaudes', 'americano'],
  ['Thé', 'Boissons chaudes', 'te'], ['Infusion verveine', 'Boissons chaudes', 'te'], ['Chocolat chaud', 'Boissons chaudes', 'americano'], ['Bière pression', 'Boissons', 'birra'], ['Demi', 'Bières', 'birra'], ['Cidre brut', 'Boissons', 'birra'],
  ['Jus d\'orange pressé', 'Boissons', 'spremuta'], ['Coca-Cola', 'Softs', 'bibita'], ['Limonade', 'Boissons', 'bibita'], ['Kir', 'Apéritifs', 'cocktail'], ['Pastis', 'Apéritifs', 'liquore'], ['Cognac', 'Digestifs', 'liquore'], ['Calvados', 'Digestifs', 'liquore'],
  // FRANCESE: piatti
  ['Soupe à l\'oignon', 'Entrées', 'zuppa'], ['Salade de chèvre chaud', 'Entrées', 'insalata'], ['Terrine de campagne', 'Entrées', 'cloche'], ['Œufs mimosa', 'Entrées', 'uovo'], ['Os à moelle', 'Entrées', 'bistecca'],
  ['Steak frites', 'Plats', 'bistecca'], ['Entrecôte sauce au poivre', 'Plats', 'bistecca'], ['Confit de canard', 'Plats', 'pollo'], ['Poulet rôti', 'Plats', 'pollo'], ['Bœuf bourguignon', 'Plats', 'cocotte'], ['Tartare de bœuf', 'Plats', 'bistecca'],
  ['Pavé de saumon', 'Plats', 'salmone'], ['Filet de bar', 'Poissons', 'pesce'], ['Sole meunière', 'Poissons', 'pesce'], ['Moules marinières', 'Plats', 'cozze'], ['Bouillabaisse', 'Plats', 'zuppa'], ['Plateau de fruits de mer', 'Mer', 'gamberi'],
  ['Gratin dauphinois', 'Accompagnements', 'patate'], ['Purée maison', 'Accompagnements', 'patate'], ['Haricots verts', 'Accompagnements', 'verdure'], ['Plateau de fromages', 'Fromages', 'formaggi'], ['Assiette de charcuterie', 'À partager', 'salumi'],
  ['Mousse au chocolat', 'Desserts', 'coppa'], ['Tarte Tatin', 'Desserts', 'crostata'], ['Île flottante', 'Desserts', 'coppa'], ['Profiteroles', 'Desserts', 'cupcake'], ['Café gourmand', 'Desserts', 'caffe'], ['Fondant au chocolat', 'Desserts', 'torta'], ['Moelleux au chocolat', 'Desserts', 'torta'],
  ['Crêpe Suzette', 'Desserts', 'crepe'], ['Galette complète', 'Galettes', 'crepe'], ['Croque-monsieur', 'Snacks', 'croque'], ['Quiche lorraine', 'Plats', 'quiche'], ['Hachis parmentier', 'Plats', 'pie'], ['Escargots de Bourgogne', 'Entrées', 'escargot'],
  // INGLESE
  ['Glass of red wine', 'Drinks', 'vino'], ['House white wine', 'Drinks', 'vino-bianco'], ['Sparkling water', 'Drinks', 'acqua'], ['Still water', 'Drinks', 'acqua'], ['Flat white', 'Coffee', 'americano'], ['Espresso', 'Coffee', 'caffe'],
  ['Pint of lager', 'Beers', 'birra'], ['Orange juice', 'Soft drinks', 'spremuta'], ['Lemonade', 'Soft drinks', 'bibita'], ['Sunday roast', 'Mains', 'fetta'], ['Grilled salmon', 'Mains', 'salmone'], ['Chicken wings', 'Starters', 'pollo'],
  ['Mashed potatoes', 'Sides', 'patate'], ['Side salad', 'Sides', 'insalata'], ['Sticky toffee pudding', 'Desserts', 'torta'], ['Apple crumble', 'Desserts', 'torta'], ['Scones', 'Bakery', 'biscotti'], ['Fish tacos', 'Mains', 'taco'],
  // SPAGNOLO
  ['Copa de vino tinto', 'Bebidas', 'vino'], ['Vino blanco', 'Bebidas', 'vino-bianco'], ['Agua mineral', 'Bebidas', 'acqua'], ['Café solo', 'Cafés', 'caffe'], ['Café con leche', 'Cafés', 'americano'], ['Caña', 'Cervezas', 'birra'], ['Cerveza', 'Bebidas', 'birra'],
  ['Zumo de naranja', 'Bebidas', 'spremuta'], ['Tortilla española', 'Tapas', 'uovo'], ['Patatas bravas', 'Tapas', 'patate'], ['Croquetas de jamón', 'Tapas', 'fritti'], ['Jamón ibérico', 'Tapas', 'salumi'], ['Gambas al ajillo', 'Tapas', 'gamberi'],
  ['Pulpo a la gallega', 'Tapas', 'polpo'], ['Paella valenciana', 'Arroces', 'risotto'], ['Pimientos de padrón', 'Tapas', 'verdure'], ['Churros con chocolate', 'Postres', 'fritti'], ['Flan', 'Postres', 'panna-cotta'], ['Crema catalana', 'Postres', 'creme-brulee'],
  // ITALIANO di base
  ['Acqua minerale', 'Bevande', 'acqua'], ['Caffè', 'Bevande', 'caffe'], ['Calice di vino della casa', 'Bevande', 'vino'], ['Vino della casa (1/4)', 'Bevande', 'vino'], ['Coperto', 'Varie', 'pane'],
];

test('regole delle illustrazioni: nomi reali in quattro lingue', () => {
  for (const [name, sec, key] of CASES) assert.equal(iconRule({ name }, sec), key, `${name} (${sec})`);
});

test('ogni chiave delle regole ha il suo disegno', () => {
  for (const k of FOOD_ICON_KEYS) assert.ok(foodIcon(k).includes('<svg'), k);
});
