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
  ['Soupe à l\'oignon', 'Entrées', 'zuppa'], ['Salade de chèvre chaud', 'Entrées', 'insalata'], ['Terrine de campagne', 'Entrées', 'cloche'], ['Œufs mimosa', 'Entrées', 'uovo'], ['Os à moelle', 'Entrées', 'carne'],
  ['Steak frites', 'Plats', 'carne'], ['Entrecôte sauce au poivre', 'Plats', 'carne'], ['Confit de canard', 'Plats', 'pollo'], ['Poulet rôti', 'Plats', 'pollo'], ['Bœuf bourguignon', 'Plats', 'cocotte'], ['Tartare de bœuf', 'Plats', 'carne'],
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

// [nome, sezione, atteso, traduzione italiana facoltativa]
const CORPUS = [
  // ===== carne, cotoletta, parmigiana, gnocco fritto, polpette, polenta =====
  ['Melanzane alla parmigiana', 'Antipasti', 'lasagna'], ['Parmigiana', 'Secondi', 'lasagna'], ['Cotoletta alla milanese con patatine', 'Secondi', 'cotoletta'], ['Orecchia d\'elefante', 'Secondi', 'cotoletta'], ['Wiener Schnitzel', 'Mains', 'cotoletta'],
  ['Escalope milanaise', 'Plats', 'cotoletta'], ['Milanesa napolitana', 'Carnes', 'cotoletta'], ['Pollo alla parmigiana', 'Secondi', 'cotoletta'], ['Tonkatsu', 'Mains', 'cotoletta'], ['Risotto alla milanese', 'Primi', 'risotto'],
  ['Ossobuco alla milanese', 'Secondi', 'bistecca'], ['Costata di manzo', 'Secondi', 'bistecca'], ['Côte de bœuf', 'Plats', 'bistecca'], ['Filetto di manzo al pepe verde', 'Secondi', 'carne'], ['Entrecôte di manzo', 'Secondi', 'carne'],
  ['Agnello al forno', 'Secondi', 'carne'], ['Scaloppine al limone', 'Secondi', 'carne'], ['Brasato al Barolo', 'Secondi', 'fetta'], ['Gnocco fritto con salumi', 'Antipasti', 'gnocco-fritto'], ['Torta fritta', 'Antipasti', 'gnocco-fritto'],
  ['Crescentine fritte', 'Antipasti', 'gnocco-fritto'], ['Polpette al sugo della nonna', 'Secondi', 'polpette'], ['Albóndigas en salsa', 'Tapas', 'polpette'], ['Polpettone', 'Secondi', 'polpette'], ['Polenta e funghi', 'Primi', 'polenta'],
  ['Polenta concia', 'Primi', 'polenta'], ['Spezzatino con polenta', 'Secondi', 'cocotte'], ['Torta della nonna', 'Dolci', 'torta'],
  // ===== FRANCESE (bistrot, brasserie) =====
  ['Andouillette', 'Plats', 'salsiccia', 'Salsiccia di trippa'], ['Andouillette AAAAA, moutarde', 'Plats', 'salsiccia'], ['Boudin noir aux pommes', 'Plats', 'salsiccia'], ['Saucisse de Morteau', 'Plats', 'salsiccia'], ['Saucisse-purée', 'Plats', 'salsiccia'],
  ['Quenelle de brochet', 'Plats', 'pesce', 'Gnocco di luccio in salsa di gamberi'], ['Brandade de morue', 'Plats', 'pesce'], ['Filet de daurade', 'Poissons', 'pesce'], ['Pavé de cabillaud', 'Poissons', 'pesce'], ['Truite aux amandes', 'Poissons', 'pesce'],
  ['Sole meunière', 'Poissons', 'pesce'], ['Tartare de saumon', 'Entrées', 'salmone'], ['Saumon fumé', 'Entrées', 'salmone'], ['Bouillabaisse', 'Plats', 'zuppa'], ['Soupe de poissons', 'Entrées', 'zuppa'],
  ['Moules-frites', 'Plats', 'cozze'], ['Moules marinières', 'Plats', 'cozze'], ['Huîtres de Cancale (6)', 'Fruits de mer', 'ostriche'], ['Douzaine d\'huîtres', 'Fruits de mer', 'ostriche'], ['Coquilles Saint-Jacques', 'Plats', 'vongole'],
  ['Crevettes sautées à l\'ail', 'Entrées', 'gamberi'], ['Homard bleu', 'Plats', 'aragosta'], ['Langoustines', 'Plats', 'gamberi'], ['Plateau de fruits de mer', 'Fruits de mer', 'gamberi'], ['Calamars à la plancha', 'Plats', 'calamaro'],
  ['Poulpe grillé', 'Plats', 'polpo'], ['Escargots de Bourgogne', 'Entrées', 'escargot'], ['Cuisses de grenouilles', 'Entrées', 'pollo'], ['Foie gras maison', 'Entrées', 'cloche'], ['Terrine de campagne', 'Entrées', 'cloche'],
  ['Pâté en croûte', 'Entrées', 'cloche'], ['Rillettes de porc', 'Entrées', 'cloche'], ['Œufs mimosa', 'Entrées', 'uovo'], ['Œuf cocotte', 'Entrées', 'uovo'], ['Œufs en meurette', 'Entrées', 'uovo', 'Uova in camicia al vino rosso'],
  ['Soupe à l\'oignon gratinée', 'Entrées', 'zuppa'], ['Velouté de potimarron', 'Entrées', 'zuppa'], ['Salade lyonnaise', 'Entrées', 'insalata'], ['Salade niçoise', 'Entrées', 'insalata'], ['Salade de chèvre chaud', 'Entrées', 'insalata'],
  ['Poireaux vinaigrette', 'Entrées', 'verdure'], ['Asperges blanches', 'Entrées', 'verdure'], ['Os à moelle', 'Entrées', 'carne'], ['Carpaccio de bœuf', 'Entrées', 'fetta'], ['Steak tartare', 'Plats', 'carne'],
  ['Entrecôte frites', 'Plats', 'carne'], ['Steak frites', 'Plats', 'carne'], ['Bavette à l\'échalote', 'Plats', 'carne'], ['Côte de bœuf (2 pers.)', 'Plats', 'bistecca'], ['Faux-filet sauce au poivre', 'Plats', 'carne'],
  ['Tournedos Rossini', 'Plats', 'carne'], ['Bœuf bourguignon', 'Plats', 'cocotte'], ['Blanquette de veau', 'Plats', 'cocotte'], ['Pot-au-feu', 'Plats', 'cocotte'], ['Navarin d\'agneau', 'Plats', 'cocotte'],
  ['Daube provençale', 'Plats', 'cocotte'], ['Cassoulet', 'Plats', 'cocotte'], ['Coq au vin', 'Plats', 'cocotte'], ['Choucroute garnie', 'Plats', 'salsiccia'], ['Hachis parmentier', 'Plats', 'pie'],
  ['Gigot d\'agneau', 'Plats', 'fetta'], ['Souris d\'agneau', 'Plats', 'carne'], ['Magret de canard', 'Plats', 'pollo'], ['Confit de canard', 'Plats', 'pollo'], ['Poulet rôti', 'Plats', 'pollo'],
  ['Suprême de volaille', 'Plats', 'petto-pollo'], ['Joue de bœuf braisée', 'Plats', 'carne'], ['Tête de veau', 'Plats', 'carne'], ['Ris de veau', 'Plats', 'carne'], ['Rognons de veau', 'Plats', 'carne'],
  ['Croque-monsieur', 'Snacks', 'croque'], ['Croque-madame', 'Snacks', 'croque'], ['Quiche lorraine', 'Plats', 'quiche'], ['Tarte flambée', 'Plats', 'quiche'], ['Galette complète', 'Galettes', 'crepe'],
  ['Crêpe beurre sucre', 'Crêpes', 'crepe'], ['Croissant', 'Petit-déjeuner', 'cornetto'], ['Pain au chocolat', 'Petit-déjeuner', 'cornetto'], ['Tartine beurre confiture', 'Petit-déjeuner', 'pane'], ['Jambon-beurre', 'Sandwichs', 'baguette'],
  ['Gratin dauphinois', 'Accompagnements', 'patate'], ['Purée maison', 'Accompagnements', 'patate'], ['Frites maison', 'Accompagnements', 'patatine'], ['Haricots verts', 'Accompagnements', 'verdure'], ['Ratatouille', 'Accompagnements', 'verdure'],
  ['Riz pilaf', 'Accompagnements', 'risotto'], ['Risotto aux cèpes', 'Plats', 'risotto'], ['Plateau de fromages', 'Fromages', 'formaggi'], ['Assiette de charcuterie', 'À partager', 'salumi'], ['Planche mixte', 'À partager', 'salumi'],
  ['Mousse au chocolat', 'Desserts', 'coppa'], ['Crème brûlée', 'Desserts', 'creme-brulee'], ['Crème caramel', 'Desserts', 'creme-brulee'], ['Île flottante', 'Desserts', 'coppa'], ['Tarte Tatin', 'Desserts', 'crostata'],
  ['Tarte au citron meringuée', 'Desserts', 'crostata'], ['Profiteroles', 'Desserts', 'cupcake'], ['Paris-Brest', 'Desserts', 'cupcake'], ['Éclair au café', 'Desserts', 'eclair'], ['Fondant au chocolat', 'Desserts', 'torta'],
  ['Moelleux au chocolat', 'Desserts', 'torta'], ['Baba au rhum', 'Desserts', 'torta'], ['Café gourmand', 'Desserts', 'caffe'], ['Coupe glacée', 'Desserts', 'coppetta'], ['Sorbet citron', 'Desserts', 'gelato'],
  ['Macarons', 'Desserts', 'macaron'], ['Clafoutis aux cerises', 'Desserts', 'torta'], ['Riz au lait', 'Desserts', 'coppa'], ['Crêpe Suzette', 'Desserts', 'crepe'], ['Fraisier', 'Desserts', 'torta'],
  // ===== ITALIANO =====
  ['Spaghetti alla carbonara', 'Primi', 'spaghetti'], ['Tagliatelle al ragù', 'Primi', 'spaghetti'], ['Penne all\'arrabbiata', 'Primi', 'pasta'], ['Lasagne alla bolognese', 'Primi', 'lasagna'], ['Tortellini in brodo', 'Primi', 'ravioli'],
  ['Gnocchi al pomodoro', 'Primi', 'gnocchi'], ['Risotto alla milanese', 'Primi', 'risotto'], ['Pasta e fagioli', 'Primi', 'pasta'], ['Minestrone', 'Primi', 'zuppa'], ['Ribollita', 'Primi', 'zuppa'],
  ['Orecchiette cime di rapa', 'Primi', 'pasta'], ['Paccheri allo scoglio', 'Primi', 'pasta'], ['Spaghetti alle vongole', 'Primi', 'spaghetti'], ['Linguine all\'astice', 'Primi', 'spaghetti'], ['Pici cacio e pepe', 'Primi', 'spaghetti'],
  ['Bistecca alla fiorentina', 'Secondi', 'bistecca'], ['Tagliata di manzo', 'Secondi', 'fetta'], ['Cotoletta alla milanese', 'Secondi', 'cotoletta'], ['Ossobuco con polenta', 'Secondi', 'bistecca'], ['Saltimbocca alla romana', 'Secondi', 'carne'],
  ['Pollo alla cacciatora', 'Secondi', 'pollo'], ['Petto di pollo alla griglia', 'Secondi', 'petto-pollo'], ['Coniglio in umido', 'Secondi', 'pollo'], ['Arrosto di maiale', 'Secondi', 'fetta'], ['Porchetta', 'Secondi', 'fetta'],
  ['Spezzatino con patate', 'Secondi', 'cocotte'], ['Polpette al sugo', 'Secondi', 'polpette'], ['Salsiccia e friarielli', 'Secondi', 'salsiccia'], ['Grigliata di carne', 'Secondi', 'carne'], ['Frittura di paranza', 'Secondi', 'fritti'],
  ['Branzino al forno', 'Secondi', 'pesce'], ['Orata alla griglia', 'Secondi', 'pesce'], ['Baccalà alla vicentina', 'Secondi', 'pesce'], ['Fritto misto di mare', 'Secondi', 'fritti'], ['Polpo alla luciana', 'Secondi', 'polpo'],
  ['Gamberoni alla griglia', 'Secondi', 'gamberi'], ['Impepata di cozze', 'Antipasti', 'cozze'], ['Sautè di vongole', 'Antipasti', 'vongole'], ['Calamari ripieni', 'Secondi', 'calamaro'], ['Seppie in umido', 'Secondi', 'calamaro'],
  ['Tagliere di salumi', 'Antipasti', 'salumi'], ['Prosciutto e melone', 'Antipasti', 'salumi'], ['Vitello tonnato', 'Antipasti', 'fetta'], ['Carpaccio di manzo', 'Antipasti', 'fetta'], ['Bruschetta al pomodoro', 'Antipasti', 'bruschetta'],
  ['Caprese', 'Antipasti', 'mozzarella'], ['Burrata con pomodorini', 'Antipasti', 'mozzarella'], ['Parmigiana di melanzane', 'Antipasti', 'lasagna'], ['Arancini', 'Antipasti', 'arancino'], ['Supplì', 'Antipasti', 'arancino'],
  ['Olive all\'ascolana', 'Antipasti', 'fritti'], ['Fiori di zucca fritti', 'Antipasti', 'fritti'], ['Insalata mista', 'Contorni', 'insalata'], ['Patate al forno', 'Contorni', 'patate'], ['Verdure grigliate', 'Contorni', 'verdure'],
  ['Spinaci saltati', 'Contorni', 'verdure'], ['Pizza Margherita', 'Pizze', 'pizza'], ['Diavola', 'Pizze rosse', 'pizza'], ['Calzone', 'Pizze', 'pizza'], ['Focaccia al rosmarino', 'Forno', 'focaccia'],
  ['Tiramisù', 'Dolci', 'tiramisu'], ['Panna cotta ai frutti di bosco', 'Dolci', 'panna-cotta'], ['Cannolo siciliano', 'Dolci', 'cannolo'], ['Cheesecake', 'Dolci', 'cheesecake'], ['Torta della nonna', 'Dolci', 'torta'],
  ['Crostata di frutta', 'Dolci', 'crostata'], ['Semifreddo al torroncino', 'Dolci', 'coppa'], ['Affogato al caffè', 'Dolci', 'gelato'], ['Sorbetto al limone', 'Dolci', 'gelato'], ['Babà', 'Dolci', 'torta'],
  // ===== SPAGNOLO =====
  ['Tortilla española', 'Tapas', 'uovo'], ['Patatas bravas', 'Tapas', 'patate'], ['Croquetas de jamón', 'Tapas', 'fritti'], ['Jamón ibérico de bellota', 'Tapas', 'salumi'], ['Chorizo a la sidra', 'Tapas', 'salsiccia'],
  ['Gambas al ajillo', 'Tapas', 'gamberi'], ['Pulpo a la gallega', 'Tapas', 'polpo'], ['Calamares a la romana', 'Tapas', 'fritti'], ['Boquerones en vinagre', 'Tapas', 'pesce'], ['Pimientos de Padrón', 'Tapas', 'verdure'],
  ['Pan con tomate', 'Tapas', 'pane'], ['Gazpacho', 'Entrantes', 'zuppa'], ['Salmorejo', 'Entrantes', 'zuppa'], ['Ensalada mixta', 'Entrantes', 'insalata'], ['Paella valenciana', 'Arroces', 'risotto'],
  ['Paella de marisco', 'Arroces', 'risotto'], ['Arroz negro', 'Arroces', 'risotto'], ['Fideuà', 'Arroces', 'spaghetti'], ['Chuletón de buey', 'Carnes', 'bistecca'], ['Secreto ibérico', 'Carnes', 'carne'],
  ['Cochinillo asado', 'Carnes', 'fetta'], ['Pollo al ajillo', 'Carnes', 'pollo'], ['Merluza a la vasca', 'Pescados', 'pesce'], ['Bacalao al pil pil', 'Pescados', 'pesce'], ['Dorada a la sal', 'Pescados', 'pesce'],
  ['Mejillones al vapor', 'Mariscos', 'cozze'], ['Almejas a la marinera', 'Mariscos', 'vongole'], ['Churros con chocolate', 'Postres', 'fritti'], ['Flan casero', 'Postres', 'panna-cotta'], ['Crema catalana', 'Postres', 'creme-brulee'],
  ['Tarta de queso', 'Postres', 'cheesecake'], ['Arroz con leche', 'Postres', 'coppa'], ['Tarta de Santiago', 'Postres', 'torta'],
  // ===== INGLESE / IRLANDESE =====
  ['Fish and chips', 'Mains', 'fish-chips'], ['Beer-battered cod', 'Mains', 'pesce'], ['Irish stew', 'Mains', 'cocotte'], ['Beef and Guinness pie', 'Mains', 'pie'], ['Shepherd\'s pie', 'Mains', 'pie'],
  ['Bangers and mash', 'Mains', 'salsiccia'], ['Sunday roast', 'Mains', 'fetta'], ['Roast chicken', 'Mains', 'pollo'], ['Chicken wings', 'Starters', 'pollo'], ['Buffalo wings', 'Starters', 'pollo'],
  ['Sirloin steak', 'Mains', 'carne'], ['Ribeye 10oz', 'Grill', 'carne'], ['BBQ ribs', 'Grill', 'costine'], ['Pulled pork sandwich', 'Sandwiches', 'panino'], ['Club sandwich', 'Sandwiches', 'panino'],
  ['Cheeseburger', 'Burgers', 'burger'], ['Seafood chowder', 'Starters', 'zuppa'], ['Soup of the day', 'Starters', 'zuppa'], ['Prawn cocktail', 'Starters', 'gamberi'], ['Smoked salmon', 'Starters', 'salmone'],
  ['Caesar salad', 'Salads', 'insalata'], ['Full Irish breakfast', 'Breakfast', 'colazione'], ['Eggs Benedict', 'Breakfast', 'uovo'], ['Scrambled eggs on toast', 'Breakfast', 'uovo'], ['Pancakes with maple syrup', 'Breakfast', 'pancake'],
  ['Porridge', 'Breakfast', 'yogurt'], ['Mashed potatoes', 'Sides', 'patate'], ['Chips', 'Sides', 'patatine'], ['Onion rings', 'Sides', 'fritti'], ['Side salad', 'Sides', 'insalata'],
  ['Soda bread', 'Sides', 'soda-bread'], ['Sticky toffee pudding', 'Desserts', 'torta'], ['Apple crumble', 'Desserts', 'torta'], ['Bread and butter pudding', 'Desserts', 'torta'], ['Brownie with ice cream', 'Desserts', 'torta'],
  ['Scones with cream', 'Desserts', 'biscotti'], ['Eton mess', 'Desserts', 'coppa'], ['Irish coffee', 'Hot drinks', 'irish-coffee'], ['Guinness', 'Beers', 'stout'], ['Pint of lager', 'Beers', 'birra'],
  // ===== GIAPPONESE =====
  ['Sushi misto', 'Sushi', 'maki'], ['Nigiri salmone', 'Sushi', 'nigiri'], ['Sashimi moriawase', 'Sushi', 'nigiri'], ['California roll', 'Sushi', 'maki'], ['Temaki tonno', 'Sushi', 'nigiri'],
  ['Tonkotsu ramen', 'Ramen', 'ramen'], ['Miso soup', 'Starters', 'zuppa'], ['Gyoza', 'Starters', 'gyoza'], ['Edamame', 'Starters', 'edamame'], ['Takoyaki', 'Starters', 'takoyaki'],
  ['Ebi tempura', 'Starters', 'tempura'], ['Chicken karaage', 'Starters', 'fritti'], ['Katsudon', 'Rice', 'donburi'], ['Chirashi', 'Rice', 'donburi'], ['Onigiri', 'Rice', 'onigiri'],
  ['Bento box', 'Mains', 'bento'], ['Yakitori', 'Grill', 'spiedino'], ['Udon', 'Noodles', 'ramen'], ['Mochi', 'Desserts', 'dango'], ['Matcha latte', 'Drinks', 'matcha'], ['Sake caldo', 'Drinks', 'sake'],
  // ===== BEVANDE (tutte le lingue) =====
  ['Verre de Côtes-du-Rhône', 'Boissons', 'vino'], ['Pichet de rosé', 'Boissons', 'vino'], ['Verre de Chablis', 'Vins', 'vino-bianco'], ['Coupe de champagne', 'Boissons', 'bollicine'], ['Kir', 'Apéritifs', 'cocktail'],
  ['Pastis', 'Apéritifs', 'liquore'], ['Eau minérale', 'Boissons', 'acqua'], ['Carafe d\'eau', 'Boissons', 'bicchiere-acqua'], ['Café', 'Boissons chaudes', 'caffe'], ['Café crème', 'Boissons chaudes', 'americano'],
  ['Thé', 'Boissons chaudes', 'te'], ['Chocolat chaud', 'Boissons chaudes', 'americano'], ['Demi', 'Bières', 'birra'], ['Cidre brut', 'Boissons', 'birra'], ['Jus d\'orange pressé', 'Boissons', 'spremuta'],
  ['Coca-Cola', 'Softs', 'bibita'], ['Calice di vino della casa', 'Bevande', 'vino'], ['Acqua minerale', 'Bevande', 'acqua'], ['Caffè', 'Bevande', 'caffe'], ['Cappuccino', 'Caffetteria', 'americano'],
  ['Aperol Spritz', 'Aperitivi', 'spritz'], ['Negroni', 'Cocktail', 'cocktail'], ['Limoncello', 'Digestivi', 'liquore'], ['Prosecco', 'Bollicine', 'bollicine'], ['Copa de vino tinto', 'Bebidas', 'vino'],
  ['Caña', 'Cervezas', 'birra'], ['Agua mineral', 'Bebidas', 'acqua'], ['Café con leche', 'Cafés', 'americano'], ['Sangría', 'Bebidas', 'cocktail'], ['Glass of house red', 'Wine', 'vino'],
  ['Still water', 'Drinks', 'acqua'], ['Flat white', 'Coffee', 'americano'], ['Lemonade', 'Soft drinks', 'bibita'], ['Jameson', 'Whiskey', 'whisky'], ['Americano', 'Cocktail', 'cocktail'], ['Caffè americano', 'Caffetteria', 'americano'],
];


test('archivio: piatti e bevande reali di sei cucine (con il nome tradotto quando serve)', () => {
  for (const [name, sec, key, it] of CORPUS) assert.equal(iconRule({ name, ...(it ? { i18n: { it: { name: it } } } : {}) }, sec), key, `${name} (${sec})`);
});

test('regole delle illustrazioni: nomi reali in quattro lingue', () => {
  for (const [name, sec, key] of CASES) assert.equal(iconRule({ name }, sec), key, `${name} (${sec})`);
});

test('ogni chiave delle regole ha il suo disegno', () => {
  for (const k of FOOD_ICON_KEYS) assert.ok(foodIcon(k).includes('<svg'), k);
});
