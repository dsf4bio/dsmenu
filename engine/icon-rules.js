// =====================================================================
// Scelta automatica dell'illustrazione dal nome del piatto e dalla sezione.
// Solo regole, senza disegni: la usano il menu online (engine/icons-food.js), il gestionale
// e le funzioni Lia, Robert e menu-ai (copiate da tools/v2-sync.mjs), così tutti scelgono allo stesso modo.
// =====================================================================

export const FOOD_ICON_LABELS = {"pizza":"Pizza (spicchio)","pizza-tonda":"Pizza intera","burger":"Hamburger","patatine":"Patatine","pasta":"Pasta (ciotola)","spaghetti":"Spaghetti","risotto":"Risotto","insalata":"Insalata","bistecca":"Bistecca con l'osso (fiorentina)","pollo":"Pollo (coscia)","petto-pollo":"Petto di pollo alla griglia","pesce":"Pesce","gamberi":"Gamberi / crostacei","kebab":"Kebab","spiedino":"Spiedino","wrap":"Wrap / rotolo","piadina":"Piadina","maki":"Sushi (maki)","nigiri":"Nigiri / sashimi","ramen":"Ramen / noodle","zuppa":"Zuppa","panino":"Panino","hotdog":"Hot dog","fritti":"Fritti","gelato":"Gelato (cono)","coppetta":"Gelato (coppetta)","torta":"Torta","cupcake":"Cupcake / pasticcino","cornetto":"Cornetto","ciambella":"Ciambella","biscotti":"Biscotti","coppa":"Dolce al cucchiaio","caffe":"Caffè espresso","te":"Tè","vino":"Vino rosso (calice)","bollicine":"Bollicine","birra":"Birra (boccale)","pinta":"Birra (pinta)","luppolo":"Luppolo","cocktail":"Cocktail","spritz":"Spritz","bibita":"Bibita","acqua":"Acqua (bottiglia)","formaggi":"Formaggi","pane":"Pane","uovo":"Uovo","cloche":"Ingredienti (generico)","lasagna":"Lasagne","ravioli":"Ravioli / pasta ripiena","gnocchi":"Gnocchi","tiramisu":"Tiramisù","cannolo":"Cannolo","bruschetta":"Bruschetta","arancino":"Arancino","salumi":"Salumi","mozzarella":"Mozzarella / caprese","baguette":"Baguette","crepe":"Crêpe","quiche":"Quiche / torta salata","escargot":"Escargot (lumache)","macaron":"Macaron","creme-brulee":"Crème brûlée","eclair":"Éclair","croque":"Croque-monsieur","cozze":"Cozze / moules","cocotte":"Stufato (carne e verdure)","gyoza":"Gyoza / ravioli al vapore","tempura":"Tempura","onigiri":"Onigiri","bento":"Bento","edamame":"Edamame","takoyaki":"Takoyaki","donburi":"Donburi (ciotola di riso)","sake":"Sake","matcha":"Matcha","dango":"Mochi / dango","fish-chips":"Fish and chips","colazione":"Colazione irlandese","soda-bread":"Soda bread","irish-coffee":"Irish coffee","stout":"Stout (pinta scura)","whisky":"Whisky / whiskey","pie":"Pie (fetta di pasticcio)","ostriche":"Ostriche","salsiccia":"Salsicce","bicchiere-acqua":"Bicchiere d'acqua","fetta":"Fetta di carne / arrosto","polpo":"Polpo","vino-bianco":"Vino bianco (calice)","americano":"Caffè americano / cappuccino","salmone":"Salmone (trancio)","vongole":"Vongole / molluschi","aragosta":"Aragosta / astice / granchio","calamaro":"Calamaro / seppia","costine":"Costine (ribs)","taco":"Taco / tex-mex","nachos":"Nachos","poke":"Poke / bowl","hummus":"Hummus / mezze","curry":"Curry","bao":"Bao","focaccia":"Focaccia / pinsa","olive":"Olive","frutta-secca":"Frutta secca / stuzzichini","funghi":"Funghi","carciofo":"Carciofi","melanzana":"Melanzane","verdure":"Verdure grigliate","patate":"Patate al forno","pancake":"Pancake","waffle":"Waffle","cheesecake":"Cheesecake","panna-cotta":"Panna cotta / budino","crostata":"Crostata","cioccolato":"Cioccolato","frutta":"Frutta / macedonia","yogurt":"Yogurt / granola","spremuta":"Spremuta / succo","frullato":"Frullato / milkshake","liquore":"Amaro / liquore","te-freddo":"Tè freddo","cotoletta":"Cotoletta alla milanese","carne":"Carne (trancio)","gnocco-fritto":"Gnocco fritto","polpette":"Polpette al sugo","polenta":"Polenta"};
export const FOOD_ICON_KEYS = Object.keys(FOOD_ICON_LABELS);

// ---------- scelta automatica dal nome del piatto e della sezione ----------
// Prima la FORMA del prodotto (piadina, kebab, burger, pizza, birra…): una piadina ha sempre la piadina,
// qualunque sia la farcitura; un burger il burger; una birra il boccale. Si cerca nel nome e poi nel titolo
// della sezione ("Piadine classiche" → tutte piadine). Poi gli ingredienti, nell'ordine qui sotto.
const STRONG = [
  ['uovo', /\b(eggs? (on|benedict|royale|florentine|and bacon)|scrambled eggs|poached eggs|fried eggs|oeufs? (brouilles|poches?|cocotte|mimosa|meurette|au plat)|huevos (rotos|rancheros|revueltos|fritos))/],
  ['fish-chips', /\bfish ?(and|&|n'|e) ?chips\b/],
  ['nachos', /\b(nachos|tortilla chips)/],
  ['patatine', /\b(patatin|fries|chips|patate fritte|patatas fritas|french fries|papas fritas)|(^ |portion de |cornet de |barquette de |side of )frites/],
  ['croque', /\bcroque[ -]?(monsieur|madame)\b|\bcroques?\b/],
  ['baguette', /\b(jambon[ -]beurre|baguettes?\b)/],
  ['panino', /\b(panin|toast|tramezz|sandwich|club sandwich|bagel|tost|pulled pork)/],
  ['hotdog', /\b(hot ?dog|chili dog)/],
  ['piadina', /\b(piadin|piada|crescion|cassone|cassoni)/],
  ['taco', /\b(tacos?|quesadill\w*|fajitas?|enchilad\w*)\b/],
  ['wrap', /\b(wrap|burrito|rotol)/],
  ['kebab', /\b(kebab|kebap|doner|gyros|shawarma|durum|iskender)/],
  ['burger', /\b(burger|hamburger|cheeseburger|smash)/],
  ['pizza-tonda', /\b(lahmacun|pide)\b/],
  ['pizza', /\b(pizz(a|e|etta|ette|eria)\b|margherita|marinara|diavola|capricciosa|calzone|montanara)/],
  ['nigiri', /\b(nigiri|sashimi|gunkan|temaki)\b/],
  ['maki', /\b(sushi|maki|uramaki|hosomaki|futomaki|roll|california|dragon)\b/],
  ['ramen', /\b(ramen|udon|soba|pho|noodle)/],
  ['torta', /\b(tortin|tort[ae]\b(?! fritt))/],
  ['irish-coffee', /\birish coffee\b/],
  ['stout', /\b(stout|guinness|murphy'?s|beamish|porter)\b/],
  ['birra', /\b(\b(birr[ae]\b|birrific|beer|boccal|spina\b|pint)|\b(ipa|apa|neipa|weiss|weizen|lager|pils|ale|blanche|tripel|dubbel|saison|bock|helles|barley wine|radler|analcolica)\b|biere|bieres|cerveza|cervezas|cana\b|canas\b|demi\b(?![ -](bouteille|litre|douzaine|portion))|pression\b|cidre|cider|sidra|bier\b|beer flight|flight of (beers?|three|four|five|[0-9])|degustazione di birre|degustazione birre|planche de (bieres|degustation))/],
  ['pancake', /\b(pancakes?|hot ?cakes?|french toast|tortitas)\b/],
  ['waffle', /\b(waffles?|gaufres?|gofres?)\b/],
  ['coppetta', /\b(coupe glacee|coppa gelato|coppetta|sundae|copa de helado|banana split)/],
  ['gelato', /\b(gelat|sorbett|granit|affogato|cono|coppetta|(?<!(the|cafe|chocolat|the vert) )glaces?\b|sorbets?\b|helados?\b|ice cream)/],
];
// l'ordine conta: le parole più precise prima di quelle generiche
const RULES = [
  ['lasagna', /^ parmigiana( di)? /],
  ['gnocco-fritto', /\b(gnocc(o|hi|hino) fritt|torta fritta|crescentina fritta|crescentine fritte|pinzin|sgabei|zonzelle|chisoli)/],
  ['cotoletta', /\b(cotolett|costoletta alla milanese|(?<!(risotto|minestrone|ossobuco|osso buco) )alla milanese|orecchia d'elefante|schnitzel|escalope (milanaise|panee|viennoise)|milanesas?\b|cordon bleu|tonkatsu|chicken katsu|katsu\b|pollo impanato|scaloppin\w* impanat|breaded (chicken|pork|veal)|chicken parm|pollo alla parmigiana|veal parm)/],
  ['bistecca', /\b(fiorentina|costat|t[- ]bone|tomahawk|porterhouse|cote de boeuf|cote de veau|chuleton|ossobuc|osso buco|bistecc|cotes? de (boeuf|veau|porc|agneau))/],
  ['cheesecake', /\b(cheese ?cake|tarta de queso|gateau au fromage)/],
  ['coppa', /\b(arroz con leche|riz au lait|rice pudding|riso al latte)/],
  ['uovo', /\b(tortilla (espanola|de patatas?|de papas)|oeufs? (mimosa|cocotte|mayo|brouilles|poches?|au plat|meurette)|huevos? (rotos|fritos|estrellados|rancheros|revueltos)|scrambled eggs|eggs benedict|huevos?|oeufs?)/],
  ['cloche', /\b(foie gras|terrin|pat[eé]\b|amuse|rillettes)/],
  ['colazione', /\b(full irish|irish breakfast|english breakfast|full english|fry[ -]?up|colazione (irlandese|inglese))/],
  ['bento', /\bbento\b/],
  ['donburi', /\b(donburi|katsudon|gyudon|oyakodon|tendon|unadon|kaisendon|chirashi)\b/],
  ['poke', /\b(poke|buddha bowl|(?<!(yogurt|yoghurt|acai|smoothie|granola) )bowl)\b/],
  ['onigiri', /\bonigir/],
  ['gyoza', /\b(gyoza|gyouza|jiaozi|dumpling|raviol\w* (al vapore|giappones\w*|cines\w*))/],
  ['bao', /\b(bao|baozi|gua bao|steamed buns?)\b/],
  ['tempura', /\b(tempura|ebi fur?y)/],
  ['takoyaki', /\btakoyaki/],
  ['edamame', /\bedamame/],
  ['dango', /\b(mochi|dango|daifuku)/],
  ['lasagna', /\b(lasagn|vincisgrass|parmigiana di (melanzane|zucchine|carciofi|patate)|melanzane alla parmigiana|zucchine alla parmigiana|^ parmigiana\b)/],
  ['ravioli', /\b(raviol|tortell|agnolott|cappellett|plin\b|anolin|culurgion|mezzelun|casoncell)/],
  ['gnocchi', /\b(gnocch|gnudi|chicche)/],
  ['tiramisu', /\btiramis/],
  ['cannolo', /\bcannol/],
  ['arancino', /\b(aranc[ie]n|suppl[iì])/],
  ['bruschetta', /\b(bruschett|crostin)/],
  ['focaccia', /\b(focacc|schiacciat|pinsa|farinata|cecina|ciaccia|tigell|crescentin|sardenaira)/],
  ['escargot', /\b(escargot|lumach|snail)/],
  ['cozze', /\b(cozz|moules?\b|mussel|impepata|mejillones|moules)/],
  ['ostriche', /\b(ostric|huitre|oyster|ostras|huitres|fines de claire)/],
  ['quiche', /\b(quiche|tarte (salee|flambee)|flammkuchen|torta salata|tortino salato)/],
  ['crepe', /\b(crep|galette|crespell|crepes|galettes? (complete|bretonne|de sarrasin|saucisse))/],
  ['croque', /\bcroque[ -]?(monsieur|madame)\b|\bcroques?\b/],
  ['macaron', /\bmacaron/],
  ['creme-brulee', /\b(creme brulee|crema catalana|creme caramel)/],
  ['eclair', /\beclair/],
  ['baguette', /\b(baguette|jambon[ -]beurre)/],
  ['soda-bread', /\b(soda bread|brown bread|wheaten bread)/],
  ['pie', /\b(shepherd'?s pie|cottage pie|pot pie|pies?\b|hachis parmentier)/],
  ['cocotte', /\b(stew|stufat|spezzatin|goulash|gulasch|bourguignon|coq\b|blanquette|pot[ -]au[ -]feu|cassoulet|daube|ragout|cocotte|coddle|tajine|navarin|estouffade|civet|irish stew|guisado|estofado|ragout)/],
  ['zuppa', /\b(zupp(?!a inglese)|minestr|vellutat|miso|brodo|soup|soupe|chowder|ribollita|gazpacho|bisque|veloute|bouillabaisse|potage|sopa|caldo (gallego|de)|consomme|salmorejo|crema de (verduras|calabaza)|chowder)/],
  ['curry', /\b(curry(?!wurst)|tikka|masala|korma|vindaloo|dahl|daal|dal makhani|biryani|madras|rendang|massaman)/],
  ['spiedino', /\b(spiedin|adana|shish|arrosticin|skewer|yakitori|kofte|köfte|brochettes?|pinchos? morunos?|kebabs? de)/],
  ['pollo', /\b(cosc\w* di pollo|fusi\w* di pollo|sovracosc\w* di pollo|pollo fritto|fried chicken|chicken (drumstick|leg)|drumstick|cuisse de poulet|pilon de poulet|muslo de pollo|pollo frito)/],
  ['polpette', /\b(polpett|meatballs?|boulettes?|albondigas?|kofta|polpettone)/],
  ['fritti', /\b(croquet|croquett|churros?|beignets?|bunuelos?|accras|onion rings|fish fingers|calamares a la romana|chicken nuggets|tequenos|olive all'ascolana|ascolan)/],
  ['fritti', /\b(fritt|falafel|polpett|crocch|nugget|olive ascolane|anelli|karaage|katsu|tonkatsu|panelle|mozzarell(a|ine) in carrozza)/],
  ['risotto', /\b(risott|paella|riso|pilaf|arroz|paella|risotto)/],
  ['spaghetti', /\b(spaghett|linguin|bucatin|tagliolin|tagliatell|fettuccin|pappardell|carbonara|amatriciana|cacio e pepe|pici\b|fideua|fideos)/],
  ['pasta', /\b(pasta|pennette|penne|rigaton|paccher|orecchiett|fusill|maccheron|cannellon|bigoli|pici|trofie|strozzapret)/],
  ['polenta', /\b(polent|grits)/],
  ['salsiccia', /\b(saucisses?|andouillettes?|andouille|boudin|morteau|choucroute|bangers|chorizo|salsicc|bratwurst|merguez|wurstel|w[uü]rstel|butifarra|morcilla|cotechin|luganeg|zampone|sausages?)/],
  ['hummus', /\b(hummus|houmous|humus|baba ganoush|tahin|mezze)/],
  ['funghi', /\b(fungh|porcin|champignon|mushroom|chiodin|finferl|galletti|setas|champinon|cepes|girolles|morilles)/],
  ['carciofo', /\b(carciof|artichaut|artichoke|alcachof)/],
  ['melanzana', /\b(melanzan|aubergine|eggplant|berenjena|caponata|berenjenas)/],
  ['verdure', /\b(verdur\w* (grigliat|alla griglia|al forno|ripassat|saltat|arrost|alla piastra)|grigliata di verdur|zucchin|peperon|asparag|spinac|broccol|cavolfior|cavolo nero|cime di rapa|friariell|grilled veg|legumes|verduras|ratatouille|haricots|epinards|courgettes?|poivrons?|asperges?|brocolis?|chou[ -]?fleur|choux de bruxelles|petits pois|pimientos|espinacas|calabacin|esparragos|judias|guisantes|vegetables|green beans|roasted veg|tian|pisto|poireaux|leeks?|puerros|porri\b|friggitell)/],
  ['patate', /\b(patat[ae]\b|baked potato|jacket potato|pommes? de terre|pure di|puree|mashed|rosti\b|gratin dauphinois|papas|potato|patatas|pommes (sautees|grenaille|vapeur|dauphines?|duchesse|boulangere)|hash browns?|roast potatoes|aligot|truffade)/],
  ['insalata', /\b(insalat|salad|pok[eé]|caesar|verdur|contorn|tabul|hummus|cous ?cous|wakame|ratatouille|mezze|baba ganoush|ensaladas?|salades?|coleslaw|crudites)/],
  ['fetta', /\b(vitello tonnato|vitel tonne|rosbeef|roast beef|sunday roast|gigot|epaule d'agneau|carre d'agneau|cochinillo|lechazo|roti de)/],   // prima del pesce: il tonno qui è la salsa
  ['salmone', /\b(salmon|saumon|lachs)/],
  ['polpo', /\b(polpo|polpi|polipo|polipi|polipett|moscardin|octop|pulpo|poulpe)/],
  ['vongole', /\b(vongol|clams?\b|palourdes?|almejas?|tellin|fasolar|cannolicch|saint[- ]jacques|capesant|cappesant|vieiras?|scallops?)/],
  ['aragosta', /\b(aragost|astice|lobster|homard|langosta|bogavante|granchi|granseol|crab|crabe|cangrejo)/],
  ['calamaro', /\b(calamar|seppi|totan|squid|encornet|chipiron|sepia|seiche)/],
  ['gamberi', /\b(gamber|capesant|cappesant|scamp|aragost|astice|crostace|mazzancoll|crudo di mare|plateau (de fruits de mer|royal|de crustaces|de la mer|di crudi)|vongol|frutti di mare|calamar|seppi|gambas|crevettes?|langoustines?|prawns?|shrimps?|camarones|langostinos|cigalas|carabineros|fruits de mer|mariscos|seafood)/],
  ['pesce', /\b(pesce|caviale|salmon|tonn|branzin|orata|spigol|baccal|merluzz|rombo|ricciola|alici|acciugh|sardin|sarde|trota|pescato|fish|poissons?|(filet|dos|pave) de bar\b|bar (grille|roti|de ligne)|loup de mer|sole (meuniere|grillee|de)|filets? de sole|cabillaud|merlu|dorade|daurade|truite|thon|turbot|saint[- ]pierre|lotte|rouget|maquereau|bacalao|merluza|lubina|dorada|atun|rape\b|rodaballo|pescados?|cod\b|haddock|sea ?bass|hake|tuna|trout|mackerel|halibut|plaice|skrei|brochet|luccio|pike\b|lucio\b|brandade|boquerones?|sandre|lucioperca|perche\b|omble|anchois|gravlax)/],
  ['petto-pollo', /\b(pett\w* di (pollo|tacchino)|pollo (alla griglia|alla piastra|grigliat\w*|ai ferri)|tagliata di pollo|straccetti di pollo|chicken breast|grilled chicken|blanc de (poulet|volaille)|filet de poulet|supr[eê]me de volaille|poulet grill[eé]|pechuga|pollo a la (plancha|parrilla))/],
  ['pollo', /\b(canard|magret|duck|poulet|pollo|piccion|quaglia|conigli|chicken|alett|tacchin|anatra|faraona|poulet|volaille|pintade|caille|coquelet|wings|alitas|pato\b|confit de canard|chicken|turkey|pavo|grenouille|rane\b|cuisses? de grenouille)/],
  ['costine', /\b(costin|ribs|spare ?ribs|travers|rosticcian|baby back|costillas)/],
  ['fetta', /\b(arrost|tagliat|roast|rosbif|vitello tonnato|vitel tonne|carpaccio|porchetta|brasat|fesa|carne salada|sliced|rosticciana|cappello del prete)/],
  ['carne', /\b(bistecc|fassona|battuta|stinco|filett|manzo|costat|fiorentina|steak|entrec|carne|vitell|maial|agnell|guancia|ossobuc|cotolett|tartare|wagyu|picanha|ribs|costin|pulled|os a moelle|boeuf|beef|veau|agneau|lamb|cordero|porc\b|pork|cerdo|cochon|ternera|chuleton|solomillo|secreto iberico|presa iberica|onglet|bavette|faux[- ]filet|tournedos|chateaubriand|tripes|rognons|ris de veau|blanquette|osso buco|chuleta|carrillada|rabo de toro|saltimbocca|rib ?eye|t-bone|porterhouse|striploin|tomahawk|fillet steak|sirloin|rump steak|scaloppin|involtin|braciol|picanha)/],
  ['salsiccia', /\b(salsicc|sausage|bangers|saucisse|luganeg|cotechin|zampone|wurstel|w[uü]rst|bratwurst|currywurst|saucisses?|chorizo|morcilla|butifarra|merguez|toulouse|bratwurst)/],
  ['salumi', /\b(salum|prosciutt|salam|mortadell|bresaol|speck|culatell|lardo\b|affettat|charcuterie|jambon|nduja|tagliere(?! di formagg)|jamon|lomo embuchado|fuet|sobrasada|saucisson|cecina|coppa\b|planche (de charcuterie|mixte|apero|aperitive|du terroir|de cochonnaille)|board de charcuterie|cold cuts)/],
  ['mozzarella', /\b(mozzarell|caprese|burrat|bufala|fior di latte)/],
  ['formaggi', /\b(formagg|tagliere|cheese\b|fromage|parmigian|pecorin|gorgonzol|fromages?|quesos?|cheese ?board|comte|camembert|brie\b|roquefort|reblochon|chevre|manchego|tetilla|cheddar|stilton)/],
  ['uovo', /\b(uov|eggs?\b|œuf|oeuf|huevo|omelett|frittat|benedict|meurette|cocotte d'?oeuf)/],
  ['cornetto', /\b(cornett|brioche|croissant|pain au chocolat|sfogliat|krapfen|bombolon|chocolatines?|viennoiseries?|pains? aux raisins|napolitana|ensaimada|croissants?)/],
  ['ciambella', /\b(ciambell|donut|graffa|zeppol)/],
  ['biscotti', /\b(biscott|cookie|pasticcin|frollin|cantucc|amaretti|mignon|madeleine|scones?|shortbread|sables?|tuiles?|palmiers?|galettes bretonnes|financiers?|madeleines?|canneles?|polvorones|cookies?|biscuits?)/],
  ['cupcake', /\b(cupcake|muffin|bign[eè]|choux|profiterol|choux a la creme|religieuse|paris[- ]brest|chouquettes?)/],
  ['yogurt', /\b(yogurt|yoghurt|yaourt|skyr|granola|acai|porridge|muesli|overnight oats)/],
  ['cheesecake', /\b(cheese ?cake|tarta de queso|gateau au fromage)/],
  ['panna-cotta', /\b(panna ?cotta|budin|rice pudding|flan\b|bonet|bunet)/],
  ['coppa', /\b(panna cotta|mousse|semifredd|coppa|zuppa inglese|parfait|ile flottante|oeufs a la neige|riz au lait|arroz con leche|natillas|creme dessert|tiramisu aux|cuajada|trifle|eton mess|syllabub)/],
  ['crostata', /\b(crostat|tarte aux|tarte tatin|tartelett|tartlet|linzer|bakewell|frangipane|tart\b|tarte (au|a la|aux|fine|bourdaloue|normande))/],
  ['torta', /\b(tort|cheesecake|crostat|babà|baba|sacher|strudel|dolce|dessert|pastiera|millefoglie|tarte|brownie|cake|dolci|baklava|kunefe|lokum|fondant|moelleux|financier|clafoutis|far breton|kouign|gateaux?|tarta\b|bizcocho|crumble|carrot cake|banana bread|sponge|fraisier|opera\b|foret noire|black forest|tarta de santiago|bundt|victoria)/],
  ['te-freddo', /\b(te freddo|estathe|ice ?tea|iced tea|the glace)/],
  ['frullato', /\b(frullat|smoothie|milkshake|frapp|batido|lassi|bubble tea)/],
  ['spremuta', /\b(spremut|succo|juice|jus d|zumo|centrifug|estratto di)/],
  ['matcha', /\bmatcha/],
  ['americano', /\b(americano|caff[eè] lungo|caffe filtro|filter coffee|long black|brewed coffee|coffee|cappuccin|latte macchiato|caff[eè] latte|caffellatte|flat white|cioccolata calda|hot chocolate|chocolat chaud|mocaccino|mochaccino|cafe (creme|allonge|au lait|con leche|americano|filtre|cortado|latte)|grand creme|cafe latte|latte\b|cappuccino|flat white|chai latte|carajillo)/],
  ['cioccolato', /\b(cioccolat|chocolate|chocolat\b|pralin|gianduiott|tartufin)/],
  ['caffe', /\b(caff|espresso|ristretto|macchiat|ginseng|marocchino|cortado|orzo|deca|decaf|cafe\b|cafes\b|cafe solo|noisette|ristretto|lungo|cafe gourmand|expresso)/],
  ['matcha', /\bmatcha/],
  ['te', /^ thes? $/],
  ['te', /\b(\b(t[eè]|tea|tisan|infus|matcha|chai)\b|the (vert|noir|nature|a la menthe|menthe|earl grey|au jasmin|du jour|blanc)|infusions?|tisanes?|verveine|camomille|rooibos|herbal tea|manzanilla|poleo)/],
  ['bollicine', /\b(prosecc|champagne|franciacorta|spumant|bollicin|metodo classico|trentodoc|cava|cremant|cava\b|mousseux|petillant|sparkling wine|espumoso|blanquette de limoux|clairette)/],
  ['spritz', /\b(spritz|aperol|hugo|americano|bellini|rossini)/],
  ['liquore', /\b(amar[oi]\b|limoncell|limoncin|digestiv|grappa|mirto|sambuca|nocino|genepy|fernet|jagermeister|cognac|brandy|armagnac|calvados|chartreuse|liquor|liqueur|baileys|amaretto|vin santo|passito|pastis|ricard|anis\b|anisette|pacharan|orujo|eau[- ]de[- ]vie|digestifs?|get 27|izarra|marc de|poire williams|licor|chupito|hierbas|baileys)/],
  ['cocktail', /\b(cocktail|negroni|martini|mojito|margarita|daiquiri|old fashioned|manhattan|sour|gin|vodka|rum|tequila|mezcal|amaro|liquor|distillat|grappa|mocktail|kir\b|kir royal|aperitif maison|sangria|tinto de verano|pimms|caipirinha|pina colada|cosmopolitan|long island)/],
  ['whisky', /\b(whiske?y|bourbon|scotch|single malt|jameson|bushmills|redbreast|tullamore)/],
  ['sake', /\b(sake|nihonshu|junmai|ginjo|daiginjo|umeshu)\b/],
  ['vino-bianco', /\b(vin[oi] bianc|bianco|bianchi|blanc|white wine|soave|trebbiano|pignoletto|verdicchio|falanghina|riesling|chardonnay|sauvignon|pinot grigio|pinot bianco|gewurz|vermentino|albana|gavi|greco|fiano|ribolla|muller|grillo|passerina|pecorino d|lugana|arneis|moscato|viognier|chablis|sancerre|muscadet|albarino|verdejo|vino blanco|vin blanc|blanco|verre de blanc|pouilly|muscadet|entre[- ]deux[- ]mers|picpoul|rueda|albarino|godello|txakoli)/],
  ['vino', /\b(vino|vini|cantina|calice|soave|albana|trebbiano|pignoletto|verdicchio|falanghina|primitivo|montepulciano|dolcetto|barbera|riesling|chardonnay|sauvignon|pinot|gewurz|barolo|chianti|brunello|amarone|vermentino|lambrusco|sangiovese|nebbiolo|wine|vin\b|vins\b|verre de (rouge|rose|vin)|pichet|bordeaux|bourgogne|beaujolais|cotes[- ]du[- ]rhone|cotes? de|chateauneuf|saint[- ]emilion|medoc|pomerol|crozes|gigondas|cahors|madiran|rioja|ribera|tempranillo|garnacha|tinto|syrah|merlot|cabernet|malbec|grenache|rose\b|rosado|vinho|copa de vino|glass of (red|wine|rose)|house wine|red wine)/],
  ['bicchiere-acqua', /\b(bicchier\w* (d'?|di )acqua|acqua (al bicchiere|microfiltrat\w*|del rubinetto|di rubinetto|alla spina)|glass of water|tap water|carafe d'eau|verre d'eau)/],
  ['acqua', /\b(acqua|water|naturale|frizzante|eau min|eau plate|eau gaz|agua\b|aguas\b|eau\b|still water|sparkling water|mineral water|evian|perrier|badoit|vittel|san pellegrino|vichy)/],
  ['bibita', /\b(bibit|analcolic|da bere|bevand|drinks|milkshake|frapp|coca|cola|fanta|sprite|aranciat|limonat|soda|succo|spremut|estathe|tè freddo|ice tea|smoothie|frullat|centrifug|chinotto|ginger|tonica|ayran|lassi|bubble|limonades?|sodas?\b|softs?\b|soft drinks?|orangina|schweppes|refrescos?|gaseosa|kas\b|diabolo|sirop|tonic|cola\b|fizzy)/],
  ['frutta-secca', /\b(frutta secca|noccioline|arachid|anacard|mandorle tostate|mixed nuts|nuts\b|cacahuetes|stuzzichin|salatini)/],
  ['olive', /\b(olive\b|olives|aceitunas)/],
  ['frutta', /\b(frutt(?!i di mare)|macedoni|fragol|ananas|melon|anguria|cocomer|fruit(?!s de mer)|fruta|fraises?|berries|mango|papaya)/],
  ['pane', /\b(pane|pretzel|pan |grissin|coperto|focaccia|pita|pain\b|pains\b|bread|pan con tomate|pan tumaca|tostadas?|croutons|focaccia|tartines?)/],
];

// "Stinco alla birra", "Babà al rum": l'ingrediente non è il prodotto
const COOKED_IN = / (alla|al|allo|all'|alle|con la|con il|in pastella alla|nella|nel|au|a la|aux|and|in|with) (birra|vino|vin|rum|whisky|whiskey|cognac|porto|marsala|prosecco|champagne|caffe|cola|sake|guinness|stout|beer|biere|sidra|cidre|cider|cerveza|cava|calvados) /g;
// "Merluzzo in pastella alla birra", "Brownie con gelato": la bevanda o il contorno non è il prodotto
const SIDE = / ((beer|biere|cerveza|guinness)[- ](battered|batter)|(con|with|avec|y|served with|accompagnato da|e) (gelato|ice cream|glace|helado|una pallina di gelato|boule de glace|panna montata|chantilly|patatine( fritte)?|patate fritte|french fries|fries|frites|papas fritas|patatas fritas|chips|insalata|salad|salade|ensalada))(?= )/g;
const INGREDIENT = new Set(['bistecca', 'carne', 'pollo', 'pesce', 'gamberi', 'formaggi', 'uovo', 'pane', 'cloche', 'salsiccia', 'salumi', 'mozzarella',
  'salmone', 'vongole', 'aragosta', 'calamaro', 'costine', 'funghi', 'carciofo', 'melanzana', 'olive']);
const VEG = new Set(['funghi', 'carciofo', 'melanzana', 'olive']);   // in una sezione "Contorni" o "Insalate" vince la verdura del nome
const HOUSE = new Set(['pizza', 'piadina', 'burger', 'kebab']);
const TOPPING = new Set(['patatine', 'hotdog']);   // nel nome di una pizza o di una piadina sono il condimento
const first = (rules, t) => { if (!t.trim()) return ''; for (const [key, re] of rules) if (re.test(t)) return key; return ''; };
const clean = (v) => ` ${fold(v)} `.replace(COOKED_IN, ' ').replace(SIDE, ' ');
const fold = (v) => String(v ?? '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/œ/g, 'oe').replace(/æ/g, 'ae').replace(/ß/g, 'ss').replace(/\s+/g, ' ');

// dalla descrizione può decidere tutto tranne i contorni: "Quenelle de brochet — Sauce Nantua, riz pilaf" non è un
// risotto, "Bistecca — con patate al forno" non è una patata; un cocktail "Nebbia — Vodka, sakè, cetriolo" sì
const SIDE_KEYS = new Set(['risotto', 'patate', 'patatine', 'insalata', 'verdure', 'pane', 'focaccia', 'bruschetta', 'olive']);
const firstMain = (t) => { if (!t.trim()) return ''; for (const [key, re] of RULES) if (!SIDE_KEYS.has(key) && re.test(t)) return key; return ''; };
// nomi tradotti (it, en, fr, es): servono quando il nome originale non dice nulla ("Andouillette" → "Salsiccia di trippa")
const trNames = (it) => (it?.i18n && typeof it.i18n === 'object' ? ['it', 'en', 'fr', 'es'].map((l) => it.i18n[l]?.name).filter((n) => typeof n === 'string' && n.trim()) : []);

/**
 * Illustrazione scelta SOLO dalle regole: la forma del prodotto dal nome o dalla sezione, poi il tipo
 * di piatto, poi (nelle pizzerie, piadinerie, hamburgerie e kebab) il prodotto della casa, infine gli
 * ingredienti dal nome, dalla sezione e dalla descrizione. Il nome originale conta sempre per primo; i nomi
 * tradotti solo se l'originale non dice nulla. '' = nessuna regola riconosce il piatto.
 */
export function iconRule(it, sectionTitle = '', kind = '') {
  const [name, sec, desc] = [it?.name, sectionTitle, it?.description].map(clean);
  const trs = trNames(it).map(clean);
  const byName = (rules) => first(rules, name) || trs.reduce((k, t) => k || first(rules, t), '');
  // 1. la forma del prodotto, dal nome o dalla sezione. "Wurstel e patatine" in una pizzeria è una pizza:
  //    patatine e wurstel nel nome sono il condimento, se la sezione dice pizza, piadina, burger o kebab
  const kSec = first(STRONG, sec);
  const kName = first(STRONG, name) || (first(RULES, name) ? '' : trs.reduce((k, t) => k || first(STRONG, t), ''));
  if (kName) return HOUSE.has(kSec) && TOPPING.has(kName) ? kSec : kName;
  if (kSec) return kSec;
  // 2. il tipo di piatto (fritti, insalata, dolce, bevanda…) dal nome o dalla sezione
  const kn = byName(RULES), ks = first(RULES, sec);
  if (kn === 'americano' && ['cocktail', 'spritz', 'liquore'].includes(ks)) return ks;   // l'Americano dei cocktail non è un caffè
  if (kn && !INGREDIENT.has(kn)) return kn;
  if (VEG.has(kn) && ks === 'insalata') return kn;
  if (ks && !INGREDIENT.has(ks)) return ks;
  // 3. in una pizzeria, piadineria, hamburgeria o kebab i piatti senza indizi sono il prodotto della casa
  if (kind && HOUSE.has(kind)) return kind;
  return kn || ks || firstMain(desc) || '';
}

/** prodotto della casa: pizza, piadina, burger o kebab, se è la forma di almeno 4 piatti e della metà di quelli riconosciuti */
export function menuKind(sections) {
  const n = {}; let tot = 0;
  for (const s of Array.isArray(sections) ? sections : []) {
    for (const it of Array.isArray(s?.items) ? s.items : []) {
      const k = first(STRONG, clean(it?.name)) || first(STRONG, clean(s?.title));
      if (!k) continue;
      tot++;
      if (HOUSE.has(k)) n[k] = (n[k] || 0) + 1;
    }
  }
  const [k, c] = Object.entries(n).sort((a, b) => b[1] - a[1])[0] || [];
  return k && c >= 4 && c * 2 >= tot ? k : '';
}
