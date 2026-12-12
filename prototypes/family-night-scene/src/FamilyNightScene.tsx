// FamilyNightScene — raat ka kamra, razai ke peeche 5 dare hue kirdaar (2D flat cut-out style).
// Saare coordinates reference screenshot ke hain (1600x720 me se content 160..1440 => viewBox "160 0 1280 720"),
// isliye image ke saath compare karna aasaan hai. `frame` sirf halki animation ke liye hai (still = frame 0).
import React from 'react';

export const SCENE_W = 1280;
export const SCENE_H = 720;
export const FPS = 30;

const INK = '#2e1c1a'; // kirdaaron ki outline ka rang (dark warm brown)
const id = (s: string) => `fn-${s}`;

/* ------------------------------------------------------------------ helpers */
type Pt = [number, number];

/** Moti rounded "nali" — haath/pair/chhoti lines ke liye (outline + fill). */
const Tube = ({pts, w, fill, ink = INK, iw = 2.2}: {pts: Pt[]; w: number; fill: string; ink?: string; iw?: number}) => {
  const d = 'M' + pts.map((p) => p.join(' ')).join(' L');
  return (
    <g fill="none" strokeLinecap="round" strokeLinejoin="round">
      <path d={d} stroke={ink} strokeWidth={w + iw * 2} />
      <path d={d} stroke={fill} strokeWidth={w} />
    </g>
  );
};

/** Badi gol aankh: safed-neelgoon, chhoti pupil, upar ki palak ki line. blink 0..1 */
const Eye = ({x, y, rx = 13, ry = 9.5, px = 0, py = 0, pr = 3.6, blink = 0}: {x: number; y: number; rx?: number; ry?: number; px?: number; py?: number; pr?: number; blink?: number}) => {
  const k = 1 - 0.88 * blink;
  return (
    <g>
      <ellipse cx={x} cy={y} rx={rx} ry={ry * k} fill="#e7e5f4" stroke={INK} strokeWidth={1.4} />
      <ellipse cx={x + px} cy={y + py * k} rx={pr} ry={Math.max(0.6, pr * k)} fill="#150f1b" />
      <path d={`M${x - rx - 1},${y - 1} Q${x},${y - ry * k * 1.55 - 3} ${x + rx + 1},${y - 1}`} stroke={INK} strokeWidth={2.4} fill="none" strokeLinecap="round" />
    </g>
  );
};

const Dots = ({x, y, w, h, nx, ny, r = 1.6, fill = '#f4e6bd', op = 0.5}: {x: number; y: number; w: number; h: number; nx: number; ny: number; r?: number; fill?: string; op?: number}) => (
  <g fill={fill} opacity={op}>
    {Array.from({length: nx * ny}).map((_, i) => (
      <circle key={i} cx={x + ((i % nx) + 0.5) * (w / nx)} cy={y + (Math.floor(i / nx) + 0.5) * (h / ny)} r={r} />
    ))}
  </g>
);

/** Ek jaisi, deterministic "randomness" (frame se nahi, sirf index se). */
const hash = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};

/* ------------------------------------------------------------------ background */
const Room = () => (
  <g>
    {/* deewar */}
    <rect x={160} y={0} width={1280} height={720} fill={`url(#${id('wall')})`} />
    {/* seedhi, halki deewar-bands (plaster feel) */}
    <rect x={160} y={300} width={1280} height={2} fill="#0b1426" opacity={0.5} />

    {/* khidki + parda (left) */}
    <g>
      <rect x={197} y={50} width={296} height={326} fill="#0f1830" stroke="#1c2a48" strokeWidth={6} />
      <rect x={207} y={58} width={278} height={308} fill={`url(#${id('curtain')})`} />
      {Array.from({length: 9}).map((_, i) => (
        <rect key={i} x={207 + i * 31 + (i % 2) * 2} y={58} width={9 + (i % 3) * 3} height={308} fill={i % 2 ? '#7f9bd0' : '#22314f'} opacity={0.16} />
      ))}
      <rect x={197} y={50} width={296} height={9} fill="#0b1224" />
    </g>

    {/* ghadi */}
    <g>
      <circle cx={703} cy={112} r={50} fill="#4b1a22" />
      <circle cx={703} cy={112} r={43} fill="#b9bfd3" stroke="#1d1a26" strokeWidth={2} />
      {Array.from({length: 12}).map((_, i) => {
        const a = (i / 12) * Math.PI * 2;
        const r1 = i % 3 === 0 ? 33 : 37;
        return <line key={i} x1={703 + Math.sin(a) * r1} y1={112 - Math.cos(a) * r1} x2={703 + Math.sin(a) * 41} y2={112 - Math.cos(a) * 41} stroke="#2a2433" strokeWidth={i % 3 === 0 ? 2.6 : 1.4} />;
      })}
      <line x1={703} y1={112} x2={727} y2={101} stroke="#161320" strokeWidth={4.2} strokeLinecap="round" />
      <line x1={703} y1={112} x2={725} y2={122} stroke="#161320" strokeWidth={3} strokeLinecap="round" />
      <circle cx={703} cy={112} r={3.6} fill="#161320" />
    </g>

    {/* tasveer / frame + chhoti mala */}
    <g>
      <rect x={884} y={86} width={92} height={112} fill="#17100e" stroke="#5c4a34" strokeWidth={3} />
      <rect x={893} y={95} width={74} height={94} fill="#231b1c" />
      <path d="M918,160 L918,128 Q930,106 942,128 L942,160 Z" fill="#c9b9ac" opacity={0.55} />
      <circle cx={930} cy={121} r={6} fill="#d8c8bb" opacity={0.6} />
      <path d="M912,199 Q930,216 948,199" stroke="#d9822b" strokeWidth={4} fill="none" strokeDasharray="3 4" strokeLinecap="round" opacity={0.8} />
    </g>

    {/* daravaza (right) */}
    <g>
      <rect x={1272} y={40} width={168} height={520} fill="#09101d" />
      <rect x={1272} y={40} width={5} height={520} fill="#1a2640" />
      <rect x={1272} y={40} width={168} height={6} fill="#142038" />
    </g>

    {/* palang ka headboard */}
    <g>
      <path d="M268,560 L268,352 Q268,336 286,336 L1250,336 Q1268,336 1268,352 L1268,560 Z" fill="#1c0f0c" />
      <rect x={286} y={336} width={964} height={3} fill="#3e271d" opacity={0.7} />
      <circle cx={1278} cy={338} r={17} fill="#1c0f0c" />
      <rect x={1262} y={338} width={32} height={230} fill="#150b0a" />
      {/* neeche ka farsh (left) */}
      <rect x={160} y={470} width={190} height={100} fill="#0a1020" opacity={0.7} />
    </g>
  </g>
);

/* ------------------------------------------------------------------ characters */
type CharProps = {f: number};
const breathe = (f: number, ph: number, amp = 1.4) => Math.sin((f / FPS) * ((Math.PI * 2) / 3.4) + ph) * amp;
const blinkAmt = (f: number, offset: number) => {
  const t = (f + offset) % 126;
  return t < 6 ? 1 - Math.abs(t - 3) / 3 : 0;
};

const Father = ({f}: CharProps) => {
  const SK = '#8e5c3a', SKD = '#7a4a2e';
  const by = breathe(f, 0.2);
  return (
    <g transform={`translate(0 ${by})`}>
      {/* kurta */}
      <path d="M352,440 Q350,392 398,374 L440,364 L476,364 L518,374 Q548,390 548,440 L546,548 L352,548 Z" fill="#c1c4cf" stroke={INK} strokeWidth={2.2} />
      <line x1={458} y1={374} x2={458} y2={474} stroke="#6f7384" strokeWidth={1.6} />
      {[402, 432, 458].map((y) => <circle key={y} cx={458} cy={y} r={2.2} fill="#7b7f90" />)}
      {/* gardan + collar */}
      <rect x={440} y={290} width={36} height={80} fill={SKD} stroke={INK} strokeWidth={2.2} />
      <ellipse cx={458} cy={368} rx={31} ry={8.5} fill="#dcdee8" stroke={INK} strokeWidth={2} />
      {/* utha hua haath: kohni -> haath neeche; aasteen ke upar chhota safed bazoo */}
      <Tube pts={[[500, 414], [446, 446], [431, 556]]} w={15} fill={SK} />
      <path d="M489,404 L558,385 L563,427 L507,446 Z" fill="#cfd1da" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* kaan */}
      <ellipse cx={411} cy={288} rx={6} ry={10} fill={SK} stroke={INK} strokeWidth={2} />
      <ellipse cx={502} cy={288} rx={6} ry={10} fill={SK} stroke={INK} strokeWidth={2} />
      {/* chehra */}
      <path d="M413,236 L413,292 Q414,322 440,331 Q458,337 476,331 Q501,321 501,292 L501,236 Z" fill={SK} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* baal: katora cut + side flaps */}
      <path d="M404,262 Q398,202 442,196 Q500,190 512,232 Q518,258 506,266 L500,240 Q458,230 418,240 L412,266 Q402,272 404,262 Z" fill="#0d0d18" stroke={INK} strokeWidth={2} strokeLinejoin="round" />
      {/* bhauhein + aankhein */}
      <path d="M430,268 L452,265" stroke="#1a1010" strokeWidth={3} strokeLinecap="round" />
      <path d="M470,265 L492,268" stroke="#1a1010" strokeWidth={3} strokeLinecap="round" />
      <Eye x={441} y={283} rx={12} ry={9} px={-1} py={1} blink={blinkAmt(f, 20)} />
      <Eye x={480} y={283} rx={12} ry={9} px={-1} py={1} blink={blinkAmt(f, 20)} />
      {/* moonchh + munh */}
      <path d="M438,320 Q458,311 480,320 Q458,327 438,320 Z" fill="#180f0f" />
      <path d="M451,334 Q459,336 468,334" stroke="#3a1f1a" strokeWidth={2} fill="none" strokeLinecap="round" />
    </g>
  );
};

const Mother = ({f}: CharProps) => {
  const SK = '#b57e58';
  const by = breathe(f, 1.1);
  return (
    <g transform={`translate(0 ${by})`}>
      {/* saree (peela) + blouse (teal) */}
      <path d="M516,548 Q508,492 540,462 Q574,438 602,442 L602,548 Z" fill="#cba538" stroke={INK} strokeWidth={2.2} />
      <path d="M600,444 Q646,438 700,462 Q714,492 708,548 L600,548 Z" fill="#1f6c72" stroke={INK} strokeWidth={2.2} />
      <Dots x={604} y={448} w={100} h={96} nx={6} ny={5} r={1.5} fill="#bfe9ee" op={0.55} />
      <Dots x={520} y={450} w={80} h={96} nx={4} ny={5} r={1.5} fill="#7a5a10" op={0.5} />
      {/* gardan */}
      <rect x={598} y={380} width={28} height={66} fill="#a46d49" stroke={INK} strokeWidth={2.2} />
      {/* kohni se munh tak: bazoo + sleeve */}
      <Tube pts={[[596, 508], [612, 470], [626, 436]]} w={17} fill={SK} />
      <path d="M577,462 Q640,452 706,466 Q716,488 704,508 Q640,500 584,512 Q566,490 577,462 Z" fill="#1f6c72" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* baal peeche (side bun) + jhumka */}
      <path d="M548,330 Q542,254 608,248 Q670,248 667,332 L653,346 L652,312 Q608,296 574,312 L574,394 Q548,396 548,330 Z" fill="#15121a" stroke={INK} strokeWidth={2} strokeLinejoin="round" />
      <circle cx={560} cy={382} r={5.5} fill="#d6a437" stroke={INK} strokeWidth={1.6} />
      {/* chehra */}
      <path d="M566,312 Q566,376 596,388 Q613,395 632,386 Q656,372 655,312 Q610,298 566,312 Z" fill={SK} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* maang ka sindoor */}
      <path d="M609,254 L609,300" stroke="#c92c2c" strokeWidth={2.6} />
      <circle cx={611} cy={319} r={3.8} fill="#c92c2c" />
      <path d="M580,333 L602,331" stroke="#1b1217" strokeWidth={2.6} strokeLinecap="round" />
      <path d="M622,331 L644,333" stroke="#1b1217" strokeWidth={2.6} strokeLinecap="round" />
      <Eye x={592} y={344} rx={14} ry={10.5} px={2} py={1} blink={blinkAmt(f, 55)} />
      <Eye x={630} y={344} rx={14} ry={10.5} px={2} py={1} blink={blinkAmt(f, 55)} />
      <path d="M606,371 Q612,374 619,371" stroke="#6a2b27" strokeWidth={2} fill="none" strokeLinecap="round" />
      {/* haath munh ke paas (ungliyaan) + kangan */}
      <path d="M598,431 Q596,392 606,378 Q614,372 620,382 L624,376 Q632,368 638,378 L640,384 Q648,376 652,386 Q656,410 636,436 Q620,446 598,431 Z" fill={SK} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      <path d="M614,392 L618,414 M628,390 L630,414" stroke="#7a4a30" strokeWidth={1.6} strokeLinecap="round" />
      <path d="M598,436 Q620,446 640,432" stroke="#d9503c" strokeWidth={3.2} fill="none" strokeLinecap="round" />
    </g>
  );
};

const Grandma = ({f}: CharProps) => {
  const SK = '#c28e66', SKD = '#b17c54';
  const by = breathe(f, 2.0, 1.1);
  return (
    <g transform={`translate(0 ${by})`}>
      {/* safed saree + laal paar */}
      <path d="M702,548 Q698,430 722,396 Q746,372 768,364 L808,364 Q836,372 854,398 Q874,432 868,548 Z" fill="#e9e7e6" stroke={INK} strokeWidth={2.2} />
      <path d="M852,390 L762,544" stroke="#a62a37" strokeWidth={14} strokeLinecap="round" />
      <path d="M852,390 L762,544" stroke="#e6bd5a" strokeWidth={1.8} strokeDasharray="1 5" strokeLinecap="round" />
      {/* gardan */}
      <rect x={766} y={328} width={38} height={42} fill={SKD} stroke={INK} strokeWidth={2.2} />
      <path d="M758,366 L785,392 L812,366" fill="none" stroke={INK} strokeWidth={2} />
      {/* ghoonghat / pallu (peeche) */}
      <path d="M716,376 Q710,300 722,242 Q737,184 786,180 Q840,184 853,240 Q866,300 860,376 L842,382 L834,338 L738,338 L728,382 Z" fill="#d5d6de" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      <path d="M730,372 Q726,300 738,248 Q752,200 786,198 Q824,200 838,248 Q848,300 846,370" fill="none" stroke="#8b2431" strokeWidth={3.2} />
      {/* chehra */}
      <path d="M745,262 Q744,332 785,338 Q828,332 827,262 Q786,246 745,262 Z" fill={SK} stroke={INK} strokeWidth={2.2} />
      {/* bal (andar se grey) */}
      <path d="M744,266 Q742,214 786,210 Q830,214 828,266 Q786,246 744,266 Z" fill="#a9aab7" stroke={INK} strokeWidth={1.8} />
      <circle cx={787} cy={248} r={3.2} fill="#c92c2c" />
      {/* chashma */}
      <circle cx={772} cy={279} r={15} fill="#ffffff" fillOpacity={0.1} stroke="#8a6a3a" strokeWidth={2.2} />
      <circle cx={810} cy={279} r={15} fill="#ffffff" fillOpacity={0.1} stroke="#8a6a3a" strokeWidth={2.2} />
      <path d="M787,277 L795,277" stroke="#8a6a3a" strokeWidth={2.2} />
      <Eye x={773} y={280} rx={8.5} ry={6.8} px={2.6} py={1.2} pr={3.1} blink={blinkAmt(f, 80)} />
      <Eye x={810} y={280} rx={8.5} ry={6.8} px={2.6} py={1.2} pr={3.1} blink={blinkAmt(f, 80)} />
      <path d="M776,314 Q791,320 805,313" stroke="#6a2f26" strokeWidth={2.2} fill="none" strokeLinecap="round" />
      <path d="M748,296 Q752,300 749,306 M822,296 Q818,300 821,306" stroke="#8a5a3f" strokeWidth={1.2} fill="none" opacity={0.6} />
      {/* laal blouse ki puffy aasteen + haath jode hue (namaste) */}
      <Tube pts={[[708, 450], [736, 446], [768, 428]]} w={15} fill={SK} />
      <Tube pts={[[866, 448], [838, 452], [806, 430]]} w={15} fill={SK} />
      <path d="M690,400 Q700,382 726,390 L728,454 Q706,460 692,452 Z" fill="#8c2632" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      <path d="M842,392 Q864,380 882,398 L884,452 Q864,460 846,452 Z" fill="#8c2632" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      <ellipse cx={769} cy={428} rx={15} ry={21} transform="rotate(-12 769 428)" fill={SK} stroke={INK} strokeWidth={2.2} />
      <ellipse cx={800} cy={428} rx={15} ry={21} transform="rotate(12 800 428)" fill={SK} stroke={INK} strokeWidth={2.2} />
      <path d="M778,412 Q785,424 784,444 M790,412 Q786,424 787,444" stroke="#7a4a30" strokeWidth={1.4} fill="none" />
    </g>
  );
};

const Girl = ({f}: CharProps) => {
  const SK = '#d29a70';
  const HAIR = '#0c0e1a';
  const by = breathe(f, 0.7, 1.6);
  const braid = (pts: Pt[]) => (
    <g>
      <Tube pts={pts} w={14} fill={HAIR} iw={1.8} />
      {pts.length > 1 && Array.from({length: 7}).map((_, i) => {
        const t = (i + 0.5) / 7;
        const x = pts[0][0] + (pts[pts.length - 1][0] - pts[0][0]) * t;
        const y = pts[0][1] + (pts[pts.length - 1][1] - pts[0][1]) * t;
        return <path key={i} d={`M${x - 6},${y - 2} L${x + 6},${y + 3}`} stroke="#3a3350" strokeWidth={1.4} opacity={0.7} />;
      })}
    </g>
  );
  return (
    <g transform={`translate(0 ${by})`}>
      {/* choti peeche */}
      {braid([[894, 372], [888, 424], [885, 474]])}
      {braid([[986, 376], [991, 432], [989, 494]])}
      <path d="M980,488 L998,497 L982,508 Z M992,506 L976,512 L988,496 Z" fill="#c93a3a" stroke={INK} strokeWidth={1.4} />
      {/* baal ka gumbad */}
      <path d="M898,380 Q888,298 944,291 Q1004,293 996,380 L986,404 L906,404 Z" fill={HAIR} stroke={INK} strokeWidth={2} strokeLinejoin="round" />
      {/* gardan */}
      <rect x={927} y={424} width={34} height={44} fill="#bd845d" stroke={INK} strokeWidth={2.2} />
      {/* frock */}
      <path d="M877,548 Q873,492 902,472 L966,472 Q997,486 1001,548 Z" fill="#e08795" stroke={INK} strokeWidth={2.2} />
      <Dots x={880} y={478} w={118} h={66} nx={7} ny={4} r={1.5} fill="#fbe9ec" op={0.6} />
      <path d="M905,468 Q935,490 966,468 Q960,458 935,456 Q911,458 905,468 Z" fill="#f4ece8" stroke={INK} strokeWidth={2} />
      <path d="M868,490 Q872,474 894,481 L896,530 Q878,536 866,526 Z" fill="#e88f9d" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      <path d="M970,485 Q990,473 1001,491 L999,526 Q985,536 972,528 Z" fill="#e88f9d" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* chehra */}
      <path d="M906,354 Q905,420 941,431 Q979,419 981,354 Q944,334 906,354 Z" fill={SK} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* fringe + maang */}
      <path d="M904,356 Q922,322 947,326 Q972,322 983,356 Q962,338 947,342 Q930,338 904,356 Z" fill={HAIR} stroke={INK} strokeWidth={1.8} strokeLinejoin="round" />
      <path d="M947,292 L947,326" stroke="#4a3b55" strokeWidth={2} />
      <path d="M912,364 L933,362 M949,364 L970,366" stroke="#1b1217" strokeWidth={2.2} strokeLinecap="round" />
      <Eye x={923} y={378} rx={12.5} ry={9.5} px={-2.6} py={1.5} blink={blinkAmt(f, 35)} />
      <Eye x={958} y={381} rx={12.5} ry={9.5} px={-2.6} py={1.5} blink={blinkAmt(f, 35)} />
      <path d="M931,413 Q941,408 951,413 Q942,420 931,413 Z" fill="#6a1f26" stroke={INK} strokeWidth={1.4} />
      <path d="M934,412 L948,412" stroke="#f2eee8" strokeWidth={2} />
      {/* mutthiyaan (razai ke upar) */}
      <Tube pts={[[870, 520], [850, 512]]} w={12} fill={SK} />
      <ellipse cx={839} cy={508} rx={15} ry={11.5} fill={SK} stroke={INK} strokeWidth={2.2} />
      <path d="M829,502 L829,514 M838,500 L838,515 M847,502 L847,513" stroke="#7a4a30" strokeWidth={1.2} />
      <Tube pts={[[870, 530], [852, 531]]} w={11} fill={SK} />
      <ellipse cx={846} cy={532} rx={13} ry={10} fill={SK} stroke={INK} strokeWidth={2.2} />
    </g>
  );
};

const Boy = ({f}: CharProps) => {
  const SK = '#d9a06f';
  const SH = '#a23d3d';
  const HAIR = '#0d0f16';
  const by = breathe(f, 3.0, 1.2);
  const trem = Math.sin(f * 1.7) * 0.7; // darr se halka kaampna
  return (
    <g transform={`translate(${trem} ${by})`}>
      {/* gardan */}
      <rect x={1110} y={366} width={42} height={44} fill="#c18a5e" stroke={INK} strokeWidth={2.2} />
      {/* shirt */}
      <path d="M1040,548 Q1030,472 1050,428 Q1076,396 1108,392 L1130,420 L1152,392 Q1216,398 1239,432 Q1254,482 1249,548 Z" fill={SH} stroke={INK} strokeWidth={2.2} />
      <path d="M1108,392 L1130,420 L1152,392 Q1130,408 1108,392 Z" fill="#b57e58" stroke={INK} strokeWidth={1.8} strokeLinejoin="round" />
      <path d="M1068,472 L1214,472 L1214,482 L1068,482 Z" fill="#d36a62" opacity={0.75} />
      {/* bazoo */}
      <Tube pts={[[1052, 490], [1074, 534], [1116, 522], [1148, 480]]} w={15} fill={SK} />
      <Tube pts={[[1236, 490], [1226, 532], [1190, 526], [1182, 502]]} w={15} fill={SK} />
      <path d="M1027,434 Q1030,415 1062,421 Q1074,456 1064,488 Q1042,494 1030,480 Z" fill={SH} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      <path d="M1208,419 Q1246,412 1254,440 Q1258,472 1252,488 Q1230,494 1214,480 Z" fill={SH} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* haath mein patakha (rocket) */}
      <path d="M1157,456 L1163,421 Q1170,417 1178,421 L1181,456 Z" fill="#e0902f" stroke={INK} strokeWidth={1.8} />
      {[0, 1, 2, 3].map((i) => <path key={i} d={`M1158,${454 - i * 9} L1181,${448 - i * 9}`} stroke="#f6cf62" strokeWidth={3} />)}
      <ellipse cx={1154} cy={467} rx={21} ry={17} fill={SK} stroke={INK} strokeWidth={2.2} />
      <path d="M1138,458 Q1142,470 1138,478 M1148,452 Q1152,466 1148,480 M1160,452 Q1164,466 1160,480" stroke="#8a5a3a" strokeWidth={1.3} fill="none" />
      <ellipse cx={1182} cy={504} rx={18} ry={14} fill={SK} stroke={INK} strokeWidth={2.2} />
      <path d="M1170,498 Q1174,506 1170,512 M1180,494 Q1184,504 1180,514" stroke="#8a5a3a" strokeWidth={1.3} fill="none" />
      {/* kaan */}
      <ellipse cx={1085} cy={322} rx={6} ry={10} fill={SK} stroke={INK} strokeWidth={2} />
      <ellipse cx={1183} cy={318} rx={6} ry={10} fill={SK} stroke={INK} strokeWidth={2} />
      {/* chehra */}
      <path d="M1090,276 Q1088,355 1115,368 Q1140,377 1158,366 Q1182,352 1180,276 Z" fill={SK} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
      {/* uljhe baal + nukile fringe */}
      <path d="M1078,292 Q1068,214 1116,204 Q1172,194 1193,236 Q1204,264 1186,294 L1180,268 L1168,284 L1158,262 L1144,282 L1132,258 L1118,278 L1106,262 L1094,292 Z" fill={HAIR} stroke={INK} strokeWidth={2} strokeLinejoin="round" />
      <path d="M1100,214 Q1130,200 1168,212" stroke="#2b3040" strokeWidth={2} fill="none" opacity={0.7} />
      {/* aankhein (phati hui) + bhauhein */}
      <path d="M1108,284 L1136,288 M1150,288 L1176,282" stroke="#16101a" strokeWidth={3} strokeLinecap="round" />
      <Eye x={1123} y={305} rx={13.5} ry={10.5} px={0} py={0.5} pr={3.4} blink={blinkAmt(f, 100)} />
      <Eye x={1161} y={306} rx={13.5} ry={10.5} px={0} py={0.5} pr={3.4} blink={blinkAmt(f, 100)} />
      {/* daant dikhata dar-bhara muskaan */}
      <path d="M1128,343 Q1146,350 1164,341 Q1146,358 1128,343 Z" fill="#f2eee8" stroke={INK} strokeWidth={1.8} strokeLinejoin="round" />
      <path d="M1134,346 L1160,345" stroke="#8a8478" strokeWidth={1} />
    </g>
  );
};

/** Jo cheezein razai ke UPAR dikhti hain (kone mein baccha-haath, kapda). */
const FrontProps = () => (
  <g>
    {/* papa ki mutthi razai ke upar */}
    <Tube pts={[[431, 556], [430, 563]]} w={12} fill="#8e5c3a" />
    <ellipse cx={430} cy={563} rx={14} ry={13} fill="#8e5c3a" stroke={INK} strokeWidth={2.2} />
    <path d="M421,556 L421,570 M430,553 L430,572" stroke="#4a2a1a" strokeWidth={1.2} />
    {/* bete ke haath ka kapda */}
    <path d="M1146,520 L1186,516 L1190,560 L1150,566 Z" fill="#cdb48a" stroke={INK} strokeWidth={2} strokeLinejoin="round" opacity={0.95} />
  </g>
);

/* ------------------------------------------------------------------ quilt */
const QUILT_TOP = 'M160,548 C240,531 300,548 360,552 C440,556 520,532 600,528 C700,524 780,540 860,546 C920,550 960,545 1000,540 C1080,530 1160,546 1240,546 C1320,546 1380,531 1440,534 L1440,720 L160,720 Z';
const PALETTE = ['#2e3b6c', '#c18b2b', '#7f2a33', '#216a72', '#2c5a38', '#a8532a', '#27345e'];

const Quilt = () => {
  const cols = 9, cw = 150, rh = 118, x0 = 150, y0 = 510;
  return (
    <g>
      <clipPath id={id('quilt')}><path d={QUILT_TOP} /></clipPath>
      <g clipPath={`url(#${id('quilt')})`}>
        {Array.from({length: cols * 3}).map((_, i) => {
          const c = i % cols, r = Math.floor(i / cols);
          const x = x0 + c * cw + (r % 2 ? -60 : 0), y = y0 + r * rh;
          const col = PALETTE[Math.floor(hash(i + 3) * PALETTE.length)];
          return (
            <g key={i}>
              <rect x={x} y={y} width={cw} height={rh} fill={col} stroke="#0b0d18" strokeWidth={2} />
              <Dots x={x + 8} y={y + 8} w={cw - 16} h={rh - 16} nx={3} ny={2} r={1.7} />
              <rect x={x + 5} y={y + 5} width={cw - 10} height={rh - 10} fill="none" stroke="#f4e6bd" strokeWidth={1} strokeDasharray="3 5" opacity={0.28} />
            </g>
          );
        })}
        <path d={QUILT_TOP} fill={`url(#${id('quiltShade')})`} />
      </g>
      <path d="M160,548 C240,531 300,548 360,552 C440,556 520,532 600,528 C700,524 780,540 860,546 C920,550 960,545 1000,540 C1080,530 1160,546 1240,546 C1320,546 1380,531 1440,534" fill="none" stroke="#080a14" strokeWidth={3} />
    </g>
  );
};

/* ------------------------------------------------------------------ diya */
const Diya = ({f}: CharProps) => {
  const fl = 0.9 + 0.1 * Math.sin(f * 0.55) + 0.06 * Math.sin(f * 1.31 + 1.7);
  const sway = Math.sin(f * 0.37) * 1.2;
  return (
    <g>
      <circle cx={1311} cy={668} r={80} fill={`url(#${id('diyaGlow')})`} opacity={0.75 + 0.2 * fl} />
      <path d="M1280,688 Q1311,716 1344,688 L1338,682 L1288,682 Z" fill="#8c5a1c" stroke="#2b1a08" strokeWidth={2} />
      <path d="M1286,684 Q1311,690 1338,684" stroke="#d99a3a" strokeWidth={2} fill="none" opacity={0.8} />
      <g transform={`translate(${1311 + sway} 684) scale(1 ${fl}) translate(-1311 -684)`}>
        <path d="M1311,646 Q1322,664 1319,678 Q1311,686 1303,678 Q1300,664 1311,646 Z" fill="#ff9a2e" />
        <path d="M1311,658 Q1317,668 1315,678 Q1311,682 1307,678 Q1305,668 1311,658 Z" fill="#ffe08a" />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ main */
export const FamilyNightScene: React.FC<{frame?: number}> = ({frame = 0}) => {
  const f = frame;
  return (
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="160 0 1280 720" width={SCENE_W} height={SCENE_H} style={{display: 'block', background: '#000'}}>
      <defs>
        <linearGradient id={id('wall')} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#131f38" />
          <stop offset="0.55" stopColor="#1b2a4a" />
          <stop offset="1" stopColor="#141c32" />
        </linearGradient>
        <linearGradient id={id('curtain')} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#5a77b1" />
          <stop offset="1" stopColor="#2a3c63" />
        </linearGradient>
        <linearGradient id={id('night')} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#040916" stopOpacity="0.74" />
          <stop offset="0.6" stopColor="#040916" stopOpacity="0.56" />
          <stop offset="1" stopColor="#02040c" stopOpacity="0.74" />
        </linearGradient>
        <linearGradient id={id('quiltShade')} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#02040c" stopOpacity="0.06" />
          <stop offset="1" stopColor="#02040c" stopOpacity="0.42" />
        </linearGradient>
        <radialGradient id={id('winGlow')} cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#6f90d6" stopOpacity="0.3" />
          <stop offset="1" stopColor="#7ea2ea" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={id('beam')} x1="0" y1="0" x2="0.35" y2="1">
          <stop offset="0" stopColor="#8fb0f0" stopOpacity="0.24" />
          <stop offset="1" stopColor="#8fb0f0" stopOpacity="0" />
        </linearGradient>
        <radialGradient id={id('warm')} cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#ff9a3c" stopOpacity="0.34" />
          <stop offset="1" stopColor="#ff9a3c" stopOpacity="0" />
        </radialGradient>
        <radialGradient id={id('diyaGlow')} cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#ffb04a" stopOpacity="0.7" />
          <stop offset="1" stopColor="#ff8a20" stopOpacity="0" />
        </radialGradient>
        <radialGradient id={id('vig')} cx="0.5" cy="0.5" r="0.75">
          <stop offset="0.55" stopColor="#000" stopOpacity="0" />
          <stop offset="1" stopColor="#000" stopOpacity="0.55" />
        </radialGradient>
        {/* kirdaaron ke kinaare par halki thandi chamak (rim light) */}
        <filter id={id('rim')} x="-6%" y="-6%" width="112%" height="112%">
          <feMorphology in="SourceAlpha" operator="dilate" radius="1.7" result="d" />
          <feFlood floodColor="#b9c6f0" floodOpacity="0.24" />
          <feComposite in2="d" operator="in" result="rim" />
          <feMerge><feMergeNode in="rim" /><feMergeNode in="SourceGraphic" /></feMerge>
        </filter>
        <filter id={id('desat')} colorInterpolationFilters="sRGB"><feColorMatrix type="saturate" values="0.8" /></filter>
        <filter id={id('soft')} x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14" /></filter>
      </defs>

      <g filter={`url(#${id('desat')})`}>
      {/* 1. kamra */}
      <Room />

      {/* 2. kirdaar (peeche se aage) */}
      <g filter={`url(#${id('rim')})`}>
        <Father f={f} />
        <Mother f={f} />
        <Grandma f={f} />
        <Girl f={f} />
        <Boy f={f} />
      </g>

      {/* 3. razai (kirdaaron ke nichle hisse ko dhakti hai) */}
      <Quilt />
      <FrontProps />

      {/* 4. raat ki roshni: neela wash -> khidki ki thandi roshni -> diya ki garam roshni -> vignette */}
      <rect x={160} y={0} width={1280} height={720} fill={`url(#${id('night')})`} />
      <polygon points="207,58 485,58 640,545 150,545" fill={`url(#${id('beam')})`} filter={`url(#${id('soft')})`} />
      <ellipse cx={346} cy={214} rx={250} ry={210} fill={`url(#${id('winGlow')})`} />
      <ellipse cx={1150} cy={560} rx={330} ry={230} fill={`url(#${id('warm')})`} opacity={0.85 + 0.15 * Math.sin(f * 0.5)} />
      <Diya f={f} />
      <rect x={160} y={0} width={1280} height={720} fill={`url(#${id('vig')})`} />
      </g>
    </svg>
  );
};

export default FamilyNightScene;
