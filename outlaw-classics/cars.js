/* Fahrzeugdaten aus outlaw-classics.de (Stand 30.11.2026) */
const CARS = [
{
"id": "f5",
"name": "Ford F5 Truck",
"sub": "4x4 Pick-up, restauriert mit Patina",
"year": 1952,
"price": 27950,
"km": 15415,
"ps": 101,
"color": "Rubinrot",
"tags": [
"oldtimer",
"nutz"
],
"badge": "Highlight",
"specs": [
[
"Motor",
"3,5 l Reihen-Sechszylinder (OHV)"
],
[
"Getriebe",
"8 Gänge inkl. 4 Geländegänge"
],
[
"Antrieb",
"Allrad"
],
[
"Gewicht",
"3.060 kg leer, 6.575 kg zul."
],
[
"Papiere",
"niederländisch"
]
],
"text": "Extrem seltener, aufwendig restaurierter Ford F5 aus dem Modelljahr 1952. Lack in Rubinrot, Ladefläche komplett neu mit Holzbohlen beplankt, Sitzbank in cognacbraunem Kunstleder. Das Armaturenbrett blieb bewusst original, mit Patina. Sofort einsatzbereit, als Sammlerstück oder rollender Werbeträger.",
"img": [
"f5-00",
"f5-02",
"f5-05",
"f5-16",
"f5-24",
"f5-28",
"f5-10",
"f5-08",
"f5-11",
"f5-26"
]
},
{
"id": "mustang",
"name": "Ford Mustang Coupé",
"sub": "289er 4.7 V8, restauriert",
"year": 1966,
"price": 47950,
"km": 48798,
"ps": 224,
"color": "Rot",
"tags": [
"oldtimer"
],
"h": true,
"specs": [
[
"Motor",
"289 cui, 4,7 l V8"
],
[
"Getriebe",
"Automatik"
],
[
"Antrieb",
"Heck"
],
[
"Innen",
"Bi-Color-Leder rot/weiß mit Pferde-Prägung"
],
[
"TÜV",
"bei Kauf neu"
]
],
"text": "2020 aus den Niederlanden importiert und umfangreich restauriert. Alle Schweißarbeiten erledigt, Unterboden rostfrei und versiegelt. Sämtliches Chrom neu verchromt oder poliert, alle Verschleißteile ersetzt, Felgen und Reifen neu.",
"img": [
"mustang-00",
"mustang-03",
"mustang-06",
"mustang-12",
"mustang-13",
"mustang-16",
"mustang-24",
"mustang-35"
]
},
{
"id": "bulli",
"name": "VW Bulli T2ab „Zwitter“",
"sub": "Ehemaliger Kabelmesswagen",
"year": 1972,
"price": null,
"km": 92186,
"ps": 50,
"color": "Neptunblau",
"tags": [
"oldtimer",
"nutz"
],
"h": true,
"specs": [
[
"Motor",
"1,6 l Typ-1-Boxer"
],
[
"Getriebe",
"4 Gänge, synchronisiert"
],
[
"Innen",
"originales Kunstleder, Korbmuster"
],
[
"Zulassung",
"LKW"
],
[
"TÜV",
"05/2026"
]
],
"text": "Das gesuchte Übergangsmodell: T2a-Front mit tiefen Blinkern, T2b-Heck mit großen Rückleuchten. 1972 für fast 100.000 DM von einem Elektrobetrieb als Kabelmesswagen angeschafft. Außen frisch restauriert, innen die originale Ausstattung fantastisch erhalten.",
"img": [
"bulli-00",
"bulli-01",
"bulli-16",
"bulli-19",
"bulli-24",
"bulli-04",
"bulli-08",
"bulli-30",
"bulli-35",
"bulli-12"
]
},
{
"id": "cadillac",
"name": "Cadillac Sedan de Ville",
"sub": "Restauriertes Sammlerfahrzeug, rostfrei",
"year": 1957,
"price": null,
"km": null,
"ps": null,
"color": null,
"tags": [
"oldtimer"
],
"specs": [
[
"Zustand",
"restauriert, sehr gut"
],
[
"Karosserie",
"rostfrei"
]
],
"text": "Amerikanische Fünfzigerjahre in Reinform: Heckflossen, Chrom und Weißwandreifen. Restauriert und in sehr gutem Zustand. Weitere Bilder und Daten auf Anfrage.",
"img": [
"cadillac"
]
},
{
"id": "strich8",
"name": "Mercedes 200/8 „Strich Acht“",
"sub": "W115, seltene Serie 0,5",
"year": 1968,
"price": 17700,
"km": 35830,
"ps": 95,
"color": "Blau",
"tags": [
"oldtimer"
],
"h": true,
"specs": [
[
"Motor",
"2,0 l Vierzylinder, Vergaser"
],
[
"Getriebe",
"4 Gänge, Lenkradschaltung"
],
[
"Räder",
"originale BBS RS, dreiteilig"
],
[
"Fahrwerk",
"KAW-Federn, Koni Gelb"
],
[
"Innen",
"hellgrau, durchgehende Sitzbank"
]
],
"text": "Der Wochenend-Cruiser schlechthin: sehr geringe Laufleistung, Farbkombination Blau/Hellgrau, dezent tiefer. Originales Blaupunkt-Radio, Scheibenbremsen rundum, H-Abnahme vorhanden.",
"img": [
"strich8-00",
"strich8-29",
"strich8-31",
"strich8-33",
"strich8-05",
"strich8-13",
"strich8-22",
"strich8-12"
]
},
{
"id": "speedster",
"name": "VW Käfer Speedster",
"sub": "Aumann-Umbau, frisch lackiert",
"year": 1973,
"price": 14900,
"km": 99483,
"ps": 50,
"color": "Schwarz",
"tags": [
"oldtimer"
],
"specs": [
[
"Motor",
"Vierzylinder-Boxer"
],
[
"Getriebe",
"4 Gänge"
],
[
"Innen",
"Nappaleder cognac, Recaro"
],
[
"Umbau",
"eingetragen"
],
[
"TÜV",
"vor Kauf neu"
]
],
"text": "Von der renommierten Firma Aumann vom geschlossenen Käfer zum Speedster umgebaut und offiziell eingetragen. Früher weiß, jetzt makellos schwarz lackiert, innen cognacbraunes Nappaleder und echte Recaro-Sitze.",
"img": [
"speedster-00",
"speedster-02",
"speedster-08",
"speedster-13",
"speedster-19",
"speedster-24",
"speedster-27",
"speedster-32",
"speedster-35"
]
},
{
"id": "golf2",
"name": "VW Golf 2 GTI 16V",
"sub": "Vor-Facelift in Monzablau, teilrestauriert",
"year": 1987,
"price": 24900,
"km": 129926,
"ps": 129,
"color": "Monzablau metallic",
"tags": [
"youngtimer"
],
"h": true,
"specs": [
[
"Motor",
"1,8 l 16V"
],
[
"Getriebe",
"5 Gänge"
],
[
"Innen",
"Sportsitze Blockstreifen"
],
[
"Lack",
"neu, Originalfarbe LD5Y"
],
[
"Teile",
"Fahrwerk, Bremsen, Achse neu"
]
],
"text": "Seltenes Vorfacelift-Modell im originalen Monzablau. Neu lackiert, Vorderachse, Fahrwerk, Bremsen, Auspuff und Stoßstangen neu, dazu der originale 7-Rippen-GTI-Grill mit Doppelscheinwerfern.",
"img": [
"golf2-00",
"golf2-04",
"golf2-07",
"golf2-13",
"golf2-20",
"golf2-09",
"golf2-38"
]
},
{
"id": "corrado",
"name": "VW Corrado G60",
"sub": "Original, rostfrei, ideale Basis",
"year": 1991,
"price": 10400,
"km": 131700,
"ps": 160,
"color": "Aquablau Perleffekt",
"tags": [
"youngtimer"
],
"specs": [
[
"Motor",
"1,8 l mit G-Lader"
],
[
"Getriebe",
"5 Gänge"
],
[
"Karosserie",
"komplett rostfrei"
],
[
"Radläufe",
"original"
],
[
"Zustand",
"Ist-Zustand, TÜV neu nötig"
]
],
"text": "Aus unserem Privatbesitz. Der Lack hat gelitten, die Basis ist hervorragend: komplett rostfrei, alle Radlaufkanten original, sogar die Radhausschalen sind noch verbaut. Zwei neue Dachleisten gibt es dazu.",
"img": [
"corrado-00",
"corrado-02",
"corrado-03",
"corrado-04",
"corrado-07"
]
},
{
"id": "golf3",
"name": "VW Golf 3 GTI 16V",
"sub": "Unverbastelt, viele Neuteile",
"year": 1993,
"price": 9499,
"km": 168986,
"ps": 150,
"color": "Brilliantschwarz",
"tags": [
"youngtimer"
],
"h": true,
"specs": [
[
"Motor",
"2,0 l 16V"
],
[
"Getriebe",
"5 Gänge"
],
[
"Innen",
"Recaro, Jacquard Classic"
],
[
"Neu",
"Zahnriemen, Wasserpumpe, Bremsen"
],
[
"TÜV",
"neu"
]
],
"text": "Originalzustand aus zweiter Hand. Motordichtungen erneuert, Ventile eingeschliffen, Zahnriemen, Wasserpumpe und Bremsen neu. Mit Schiebedach, Klima und Recaro-Sitzen.",
"img": [
"golf3-00",
"golf3-01",
"golf3-02",
"golf3-04"
]
},
{
"id": "p996",
"name": "Porsche 911 Carrera 4S Cabrio",
"sub": "996 mit Werksleistungssteigerung",
"year": null,
"price": 52999,
"km": 117541,
"ps": 345,
"color": "Schwarz",
"tags": [
"sport"
],
"specs": [
[
"Motor",
"3,6 l Boxer"
],
[
"Getriebe",
"6 Gänge, manuell"
],
[
"Abgas",
"Porsche Klappen-Sportanlage"
],
[
"Innen",
"schwarzes Vollleder, elektrisch"
],
[
"Historie",
"lückenlos"
]
],
"text": "Seltenes 4S Cabrio mit Werksleistungssteigerung und Sportabgasanlage, Spurverbreiterung von H&R. Sehr guter Zustand mit lückenloser Historie.",
"img": [
"p996-00",
"p996-02",
"p996-05",
"p996-09",
"p996-12",
"p996-20",
"p996-22",
"p996-27"
]
},
{
"id": "spyder",
"name": "Porsche 718 Spyder RS",
"sub": "Weissach-Paket, GT-Silber",
"year": null,
"price": null,
"km": null,
"ps": 500,
"color": "GT-Silber",
"tags": [
"sport"
],
"badge": "Bilder folgen",
"specs": [
[
"Motor",
"4,0 l Boxer aus dem GT3"
],
[
"Paket",
"Weissach"
],
[
"Zustand",
"neuwertig, wenig km"
]
],
"text": "Exklusiver Mittelmotor-Sportwagen im neuwertigen Zustand. Mehr Bilder und Infos in Kürze.",
"img": [
"spyder"
]
},
{
"id": "defender",
"name": "Land Rover Defender 110",
"sub": "Seltene Einzelkabine mit Ladefläche",
"year": 2011,
"price": 19999,
"km": 123408,
"ps": 122,
"color": "Weiß",
"tags": [
"nutz"
],
"specs": [
[
"Motor",
"2,4 l Turbodiesel"
],
[
"Getriebe",
"6 Gänge + Untersetzung"
],
[
"Antrieb",
"permanent Allrad, sperrbar"
],
[
"Zulassung",
"LKW"
],
[
"TÜV",
"03/2026"
]
],
"text": "Selten: Defender 110 Single Cab. Zuletzt nur am Wochenende bewegt, vorher Arbeitsgerät, mit ehrlichen Gebrauchsspuren. Motor läuft sauber, Getriebe schaltet einwandfrei.",
"img": [
"defender-00",
"defender-05",
"defender-13",
"defender-26",
"defender-33",
"defender-08"
]
},
{
"id": "t5",
"name": "VW T5.2 Multivan Startline",
"sub": "Scheckheftgepflegt, mit Camping-Zubehör",
"year": 2010,
"price": 18300,
"km": 255450,
"ps": 140,
"color": "Toffeebraun metallic",
"tags": [
"nutz"
],
"badge": "Kommission",
"specs": [
[
"Motor",
"2,0 l TDI"
],
[
"Getriebe",
"6 Gänge"
],
[
"Service",
"frisch, 08/2026"
],
[
"TÜV",
"11/2027"
],
[
"Extras",
"Dachbox, Busboxx, Fahrradträger"
]
],
"text": "Im Kundenauftrag: treuer Multivan mit frischem Service und viel Outdoor-Zubehör, bereit für den nächsten Campingurlaub.",
"img": [
"t5-00",
"t5-04",
"t5-06",
"t5-11",
"t5-15",
"t5-21",
"t5-28"
]
},
{
"id": "yamaha",
"name": "Yamaha WR 400 F",
"sub": "Enduro mit nur 1.858 km",
"year": 2000,
"price": 4150,
"km": 1858,
"ps": 37,
"color": "Blau",
"tags": [
"moto"
],
"badge": "Kommission",
"specs": [
[
"Motor",
"399 ccm Einzylinder"
],
[
"Getriebe",
"5 Gänge"
],
[
"Gewicht",
"115 kg"
],
[
"TÜV",
"08/2026"
]
],
"text": "Im Kundenauftrag: unfallfreie Enduro mit Straßenzulassung und voller Leistung, nie im Rennen eingesetzt. Reifen neuwertig, Front im WR-450-F-Look.",
"img": [
"yamaha-00",
"yamaha-14",
"yamaha-15",
"yamaha-16",
"yamaha-09"
]
},
{
"id": "s4",
"name": "Audi S4 B6 Avant",
"sub": "Nogaroblau, Alcantara, V8",
"year": null,
"price": null,
"km": null,
"ps": 344,
"color": "Nogaroblau",
"tags": [
"sport",
"youngtimer"
],
"badge": "Bilder folgen",
"specs": [
[
"Motor",
"4,2 l V8"
]
],
"text": "Seltene Nogaro-Ausführung mit blau-schwarzer Alcantara-Ausstattung und sattem V8-Klang. Mehr Bilder und Infos in Kürze.",
"img": [
"s4"
]
},
{
"id": "cayenne",
"name": "Porsche Cayenne Turbo",
"sub": "Erste Baureihe (955)",
"year": null,
"price": null,
"km": null,
"ps": 450,
"color": null,
"tags": [
"sport"
],
"badge": "Bilder folgen",
"specs": [
[
"Baureihe",
"9PA / 955"
]
],
"text": "Erste Baureihe im guten Zustand. Mehr Bilder und Infos in Kürze.",
"img": [
"cayenne"
]
},
{
"id": "vr6",
"name": "VW Golf 3 Cabrio 2.8 VR6",
"sub": "VR6-Umbau, Chrom, KW-Fahrwerk",
"year": null,
"price": null,
"km": null,
"ps": null,
"color": "Blau",
"tags": [
"youngtimer"
],
"badge": "Bilder folgen",
"specs": [
[
"Umbau",
"2,8 l VR6"
],
[
"Räder",
"BBS RS verchromt"
],
[
"Fahrwerk",
"KW Gewinde, neu"
]
],
"text": "Sechszylinder-Umbau mit cleanem Motorraum und verchromtem Motor. Mehr Bilder und Infos in Kürze.",
"img": [
"vr6"
]
},
{
"id": "eos",
"name": "VW Eos 3.2 V6",
"sub": "Ab Werk mit R32-Motor",
"year": null,
"price": null,
"km": null,
"ps": 250,
"color": "Silber",
"tags": [
"sport"
],
"badge": "Bilder folgen",
"specs": [
[
"Motor",
"3,2 l VR6 (R32)"
]
],
"text": "Der seltene Eos mit dem begehrten R32-Motor ab Werk. Mehr Bilder und Infos in Kürze.",
"img": [
"eos"
]
},
{
"id": "rallye",
"name": "VW Golf 2 Rallye G60",
"sub": "Wird gerade restauriert",
"year": null,
"price": null,
"km": null,
"ps": 160,
"color": null,
"tags": [
"youngtimer"
],
"badge": "In Restauration",
"specs": [
[
"Status",
"in unserer Werkstatt"
]
],
"text": "Einer von wenigen: der Rallye Golf mit G-Lader und Syncro. Er steht gerade in Restauration. Wer früh fragt, ist zuerst dran.",
"img": [
"rallye"
]
}
];
const SOLD = [["s-992", "Porsche 911 992 Carrera 2S Cabrio"], ["s-taycan", "Porsche Taycan Sport Turismo GTS"], ["s-993-4s", "Porsche 911 993 Carrera 4S"], ["s-plymouth", "Plymouth Fury I, 1966"], ["s-kaefer", "VW Käfer 1100 Brezel, 1953"], ["s-dodge", "Dodge D-100 Sweptline"], ["s-993", "Porsche 911 993 Carrera"], ["s-m4", "BMW M4 Competition Cabrio"], ["s-190e", "Mercedes 190E 2.3 Azzurro"], ["s-awo", "Simson AWO Touren 425"], ["s-vr6", "VW Corrado VR6"], ["s-a124", "Mercedes E220 Cabrio A124"], ["s-e28", "BMW E28 535i"], ["s-997", "Porsche 997.2 Carrera 4S Cabrio"], ["s-996t", "Porsche 996 Turbo"], ["s-997t", "Porsche 997 Turbo"], ["s-jet", "VW Corrado G60 JET"], ["s-gsxr", "Suzuki GSX-R 600"], ["s-golf2", "VW Golf 2 GTI 8V"]];
