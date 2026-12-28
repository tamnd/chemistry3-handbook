/* B1, chapter 14: one marked carbon atom of glucose on its way to CO2; see figure.yaml. */
chbFigure("follow-one-carbon", (function () {
  var W = 460, H = 420, RED = "#BE123C", INK = "#374151", CX = 300, CY = 310, R = 66;
  var WORDS = {
    en: ["glucose", "pyruvate", "acetyl", "citrate", "ketoglutarate", "the four", "door", "round"],
    vi: ["glucose", "pyruvate", "acetyl", "citrate", "ketoglutarate", "phân tử 4 C", "cửa", "lượt"]
  };
  function sum(a) { return a.reduce(function (x, y) { return x + y; }, 0); }
  /* Shares of the mark on the carbon atoms, in the order of the chain. The four is [1, 2, 3, 4] of oxaloacetate; the two is [CH3, CO]. */
  function walk(atom, step) {
    var glucose = [0, 0, 0, 0, 0, 0], three, two, four = [0, 0, 0, 0], beads, lost = 0, k, left;
    glucose[atom - 1] = 1;
    if (step === 0) return { beads: glucose, lost: 0 };
    three = atom < 4 ? glucose.slice(0, 3) : [glucose[5], glucose[4], glucose[3]];
    if (step === 1) return { beads: three, lost: 0 };
    two = three.slice(0, 2);
    if (step === 2) return { beads: two, lost: three[2] };
    for (k = 3; k <= step; k++) {
      if (k % 3 === 0) { beads = [four[3], four[2], four[1], two[0], two[1], four[0]]; lost = 0; }
      else if (k % 3 === 1) { lost = beads[5]; beads = beads.slice(0, 5); }
      else {
        lost = beads[0];
        left = beads.slice(1);
        four = left.map(function (x, i) { return (x + left[3 - i]) / 2; });
        beads = four;
        two = [0, 0];
      }
    }
    return { beads: beads, lost: lost };
  }
  function kind(step) { return step < 3 ? step : 3 + step % 3; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = walk(v.atom, v.step), left = sum(w.beads), at = kind(v.step), say;
      if (v.step < 2) say = v.step ? "cut" : "start";
      else if (left === 0) say = w.lost > 0 ? "last" : "none";
      else if (w.lost > 0) say = "part";
      else say = at === 3 ? "join" : at === 5 ? "ends" : "stay";
      return { left: 100 * left, gone: 100 * w.lost, atoms: w.beads.length, round: v.step < 3 ? 0 : Math.floor(v.step / 3), say: say };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, w = walk(v.atom, v.step), at = kind(v.step), n = w.beads.length;
      var svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function text(x, y, s, anchor, more) { svg += '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '" style="font-size:16px' + (more || "") + '">' + s + "</text>"; }
      function line(d, hot) { svg += '<path d="' + d + '" fill="none" stroke="' + (hot ? RED : "#6B7280") + '" stroke-width="' + (hot ? 4 : 3) + '"/>'; }
      /* the molecule, large */
      text(230, 28, words[at] + (v.step > 2 ? ", " + words[7] + " " + m.round : ""), "middle", ";font-size:19px;font-weight:bold");
      var gap = 62, x0 = 230 - gap * (n - 1) / 2;
      svg += '<line x1="' + x0 + '" y1="82" x2="' + (x0 + gap * (n - 1)) + '" y2="82" stroke="' + INK + '" stroke-width="3"/>';
      w.beads.forEach(function (s, i) {
        var x = x0 + gap * i;
        svg += '<circle cx="' + x + '" cy="82" r="21" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2"/>';
        if (s > 0) svg += '<circle cx="' + x + '" cy="82" r="' + t.f2(20 * Math.sqrt(s)) + '" fill="' + RED + '"/>';
        text(x, 126, v.step === 0 ? String(i + 1) : s > 0 ? t.num(100 * s, s * 100 % 1 ? 1 : 0) + " %" : "C", "middle", s > 0 ? ";fill:" + RED : "");
      });
      /* the map, small */
      var stops = [[45, 190], [45, 285], [145, 285], [CX - R * 0.6, CY - R * 0.8], [CX + R * 0.96, CY + R * 0.28], [CX - R * 0.96, CY + R * 0.28]];
      line("M45 190 L45 285 L145 285 L" + stops[3][0] + " " + t.f2(stops[3][1]));
      svg += '<circle cx="' + CX + '" cy="' + CY + '" r="' + R + '" fill="none" stroke="#6B7280" stroke-width="3"/>';
      /* the three doors */
      [[95, 285, 95, 330, 95, 1, "middle"], [CX + R * 0.65, CY - R * 0.76, 385, 225, 392, 2, "start"], [CX, CY + R, CX, 398, CX + 12, 3, "start"]].forEach(function (d, i) {
        var open = at === [2, 4, 5][i], hot = open && w.lost > 0, colour = hot ? RED : open ? INK : "#9CA3AF";
        svg += '<line x1="' + t.f2(d[0]) + '" y1="' + t.f2(d[1]) + '" x2="' + d[2] + '" y2="' + d[3] + '" stroke="' + colour + '" stroke-width="' + (open ? 4 : 2) + '"/>';
        var y = [348, 222, 402][i];
        text(d[4], y, words[6] + " " + d[5], d[6], ";fill:" + colour);
        if (open) text([95, 446, 288][i], [368, 202, 402][i], "CO₂ " + t.num(m.gone, m.gone % 1 ? 1 : 0) + " %", ["middle", "end", "end"][i], ";fill:" + colour + (hot ? ";font-weight:bold" : ""));
      });
      stops.forEach(function (p, i) {
        svg += '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + (i === at ? 11 : 7) + '" fill="' + (i === at ? "#FDE68A" : "#FFFFFF") + '" stroke="' + INK + '" stroke-width="2.5"/>';
      });
      text(62, 195, words[0], "start");
      text(36, 263, "3 C", "end");
      text(145, 266, "2 C", "middle");
      text(CX - R * 0.6 - 6, CY - R * 0.8 - 16, "6 C", "middle");
      text(CX + R + 12, CY + 30, "5 C", "start");
      text(CX - R - 14, CY + 34, "4 C", "end");
      return svg;
    }
  };
})());
