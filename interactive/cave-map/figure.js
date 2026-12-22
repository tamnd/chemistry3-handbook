/* P2, chapter 10: a drop on its way through a hill. The pH of the water that is full of limestone comes from halving, as in
   cave() of figs/P2/_p2_10.py: the plus charge falls with the pH and the minus charge rises. */
chbFigure("cave-map", (function () {
  var W = 440, H = 290, KSP = Math.pow(10, -8.48), K1 = Math.pow(10, -6.35), K2 = Math.pow(10, -10.33), KH = Math.pow(10, -1.47);
  var KW = 1e-14, AIR = 4.2e-4, MG = 100090, STONE = "#D8CBB2", LINE = "#8C7B5C", WATER = "#7FA9C9", MARK = "#B3472F";
  var PLACE = [[86, 24], [86, 82], [84, 158], [88, 246]];

  function gas(p) { return -Math.log(Math.sqrt(K1 * KH * p)) / Math.LN10; }
  function full(p) {
    var lo = 3, hi = 12, k, ph, h, hco3, co3, ca;
    for (k = 0; k < 90; k++) {
      ph = (lo + hi) / 2;
      h = Math.pow(10, -ph);
      hco3 = K1 * KH * p / h;
      co3 = K2 * hco3 / h;
      ca = KSP / co3;
      if (hco3 + 2 * co3 + KW / h - h - 2 * ca > 0) hi = ph; else lo = ph;
    }
    return { ph: ph, mg: ca * MG };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.soil / 100, rock = full(p), cave = full(AIR);
      return { ph: [gas(AIR), gas(p), rock.ph, cave.ph][v.at - 1], held: [0, 0, rock.mg, cave.mg][v.at - 1],
        left: rock.mg - cave.mg, rock: rock.mg, cave: cave.mg, say: ["rain", "soil", "rock", "cave"][v.at - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, w, a;
      var n = Math.round(4 * Math.sqrt(10 * v.soil));
      var names = vi ? ["mưa", "đất", "đá vôi", "hang"] : ["rain", "soil", "limestone", "cave"];
      var held = [0, 0, m.rock, m.cave];
      /* the hill: soil, limestone and the cave with a stalactite */
      out.push('<rect x="8" y="106" width="160" height="176" fill="' + STONE + '" fill-opacity="0.55"/>');
      out.push('<rect x="8" y="54" width="160" height="52" fill="#8A6A4A"/><rect x="8" y="52" width="160" height="4" fill="#4F7F3A"/>');
      out.push('<path d="M28 274L24 236L46 206L90 196L132 206L152 236L146 274Z" fill="#F7F4EE" stroke="' + LINE + '"/>');
      out.push('<path d="M82 197L87 230H90L96 197Z" fill="' + STONE + '" stroke="' + LINE + '"/>');
      out.push('<path d="M88 54L82 106L88 140L83 170L88 197" fill="none" stroke="' + WATER + '" stroke-width="3"/>');
      /* the carbon dioxide of the soil, as dots: more gas, more dots */
      for (k = 0; k < n; k++) {
        out.push('<circle cx="' + t.f2(14 + 148 * ((k * 0.618034 + 0.13) % 1)) + '" cy="' + t.f2(62 + 38 * ((k * 0.381966 * 1.7 + 0.4) % 1)) + '" r="1.9" fill="#ffffff" fill-opacity="0.85"/>');
      }
      /* the gas that leaves the drop in the cave */
      if (v.at === 4) {
        [[60, 238], [116, 236], [66, 262], [112, 262]].forEach(function (q) { out.push('<circle cx="' + q[0] + '" cy="' + q[1] + '" r="2.4" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.7"/>'); });
      }
      for (k = 0; k < 4; k++) {
        y = PLACE[k][1];
        a = v.at === k + 1;
        out.push('<line class="ref" x1="' + (PLACE[k][0] + 9) + '" y1="' + y + '" x2="188" y2="' + y + '"/>');
        out.push('<text class="lab" x="192" y="' + (y + 4) + '"' + (a ? ' font-weight="bold"' : "") + ">" + names[k] + "</text>");
        w = held[k] * 0.6;
        if (w) out.push('<rect x="262" y="' + (y - 9) + '" width="' + t.f2(w) + '" height="18" fill="' + STONE + '" stroke="' + (a ? MARK : LINE) + '" stroke-width="' + (a ? 2.5 : 1) + '"/>');
        out.push('<text class="num" x="' + t.f2(268 + w) + '" y="' + (y + 4) + '">' + Math.round(held[k]) + "</text>");
      }
      out.push('<text class="tick" x="262" y="' + (PLACE[3][1] + 34) + '">' + (vi ? "đá vôi trong một lít, mg" : "limestone in one litre, mg") + "</text>");
      k = PLACE[v.at - 1];
      out.push('<path d="M' + k[0] + " " + (k[1] - 13) + "C" + (k[0] + 5) + " " + (k[1] - 4) + " " + (k[0] + 8) + " " + k[1] + " " + (k[0] + 8) + " " + (k[1] + 4) +
        "A8 8 0 0 1 " + (k[0] - 8) + " " + (k[1] + 4) + "C" + (k[0] - 8) + " " + k[1] + " " + (k[0] - 5) + " " + (k[1] - 4) + " " + k[0] + " " + (k[1] - 13) +
        'Z" fill="' + WATER + '" stroke="#1a1a1a" stroke-width="1.5"/>');
      return out.join("");
    },
  };
})());
