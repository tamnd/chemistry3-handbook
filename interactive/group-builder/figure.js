/* O3, chapter 2: twelve alkanes from two choices, their bill from groups and the measured heat; see figure.yaml. */
chbFigure("group-builder", (function () {
  var W = 440, H = 270, MINUS = "\u2212";
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREEN = "#0F6868", RED = "#BE123C";
  var PRICE = { CH3: 4.184 * -10.08, CH2: 4.184 * -4.95, CH: 4.184 * -1.90, C: 4.184 * 0.50, pair: 4.184 * 0.80 };
  // name, close pairs, measured heat; by the end of the chain and the number of CH2 groups
  var LIST = [
    [["ethane", 0, -84.0], ["propane", 0, -104.7], ["butane", 0, -125.6], ["pentane", 0, -146.8]],
    [["2-methylpropane", 0, -134.2], ["2-methylbutane", 1, -153.7], ["2-methylpentane", 1, -174.3], ["2-methylhexane", 1, -195.0]],
    [["2,2-dimethylpropane", 0, -167.9], ["2,2-dimethylbutane", 2, -185.6], ["2,2-dimethylpentane", 2, -206.2], ["2,2-dimethylhexane", 2, -224.7]],
  ];
  function rows(v) {
    var one = LIST[v.end][v.links], out = [["CH₃", 2 + v.end, PRICE.CH3, BLUE]];
    if (v.links) out.push(["CH₂", v.links, PRICE.CH2, ORANGE]);
    if (v.end) out.push([v.end === 1 ? "CH" : "C", 1, v.end === 1 ? PRICE.CH : PRICE.C, GREEN]);
    if (one[1]) out.push(["pair", one[1], PRICE.pair, RED]);
    return out;
  }
  function number(x) { return (x < 0 ? MINUS : "+") + Math.abs(x).toFixed(1); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = rows(v).reduce(function (s, r) { return s + r[1] * r[2]; }, 0), heat = LIST[v.end][v.links][2];
      return { bill: sum, heat: heat, gap: heat - sum, say: ["chain", "branch", "crowd"][v.end] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(cls, x, y, s, anchor, colour) {
        out.push('<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>");
      }
      function bond(x1, y1, x2, y2) { out.push('<line class="line" style="stroke-width:2" x1="' + t.f2(x1) + '" y1="' + y1 + '" x2="' + t.f2(x2) + '" y2="' + y2 + '"/>'); }
      function tile(x, y, s, colour) {
        out.push('<rect x="' + t.f2(x - 20) + '" y="' + (y - 13) + '" width="40" height="26" rx="6" fill="' + colour + '" fill-opacity="0.14" stroke="' + colour + '" stroke-width="1.4"/>');
        text("lab", x, y + 5, s, "middle");
      }
      // the chain from the left: CH3, then CH or C with its branches, then the CH2 groups, then CH3
      var line = [["CH₃", BLUE]], y = 70, step = 66, k;
      if (v.end) line.push([v.end === 1 ? "CH" : "C", GREEN]);
      for (k = 0; k < v.links; k++) line.push(["CH₂", ORANGE]);
      line.push(["CH₃", BLUE]);
      var x0 = W / 2 - step * (line.length - 1) / 2;
      line.forEach(function (g, i) {
        if (i) bond(x0 + step * i - step + 20, y, x0 + step * i - 20, y);
        tile(x0 + step * i, y, g[0], g[1]);
      });
      if (v.end) { bond(x0 + step, 37, x0 + step, 57); tile(x0 + step, 24, "CH₃", BLUE); }
      if (v.end === 2) { bond(x0 + step, 83, x0 + step, 103); tile(x0 + step, 116, "CH₃", BLUE); }
      // the bill, one line for each kind of group
      text("lab", 20, 152, LIST[v.end][v.links][0], "start");
      rows(v).forEach(function (r, i) {
        var name = r[0] === "pair" ? (vi ? "cặp sát nhau" : r[1] > 1 ? "close pairs" : "close pair") : r[0];
        text("num", 20, 173 + 18 * i, r[1] + " × " + name, "start", r[3]);
        text("num", 190, 173 + 18 * i, number(r[1] * r[2]), "end");
      });
      out.push('<line class="line" x1="20" x2="190" y1="234" y2="234"/>');
      text("num", 20, 252, vi ? "tổng" : "sum", "start");
      text("num", 190, 252, number(m.bill), "end");
      // two levels on one scale of 12 kJ/mol, with the measured heat in the middle
      var cy = 200, scale = 7, up = cy - scale * (m.bill - m.heat);
      out.push('<line x1="240" x2="310" y1="' + cy + '" y2="' + cy + '" stroke="' + ORANGE + '" stroke-width="3"/>');
      out.push('<line x1="240" x2="310" y1="' + t.f2(up) + '" y2="' + t.f2(up) + '" stroke="' + BLUE + '" stroke-width="3"/>');
      var above = up <= cy;
      text("num", 318, (above ? cy + 12 : cy - 4), (vi ? "đo được " : "measured ") + number(m.heat), "start", ORANGE);
      text("num", 318, (above ? up - 4 : up + 12), (vi ? "hoá đơn " : "bill ") + number(m.bill), "start", BLUE);
      return decimals(out.join(""), t);
    },
  };
})());
