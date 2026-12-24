/* O2, chapter 7: two aldehydes from a closed list of five, and all their aldols in a table. The row gives and the column takes, as in the still
   twin figs/O2/o2-07-table-of-four.py. The list has these fifteen aldols and no free choice. */
chbFigure("partner-picker", (function () {
  var GIVE = "#B45309", TAKE = "#1D4ED8", RED = "#B91C1C", W = 470, H = 306, S = 25;
  var NAMES = ["methanal", "ethanal", "propanal", "2-methylpropanal", "2,2-dimethylpropanal"];
  var FREE = [0, 3, 2, 1, 0];                              // H atoms on the alpha carbon; methanal has no alpha carbon
  var ALDOLS = {                                           // giver: the aldols with the five takers
    2: ["3-hydroxypropanal", "3-hydroxybutanal", "3-hydroxypentanal", "3-hydroxy-4-methylpentanal", "3-hydroxy-4,4-dimethylpentanal"],
    3: ["3-hydroxy-2-methylpropanal", "3-hydroxy-2-methylbutanal", "3-hydroxy-2-methylpentanal", "3-hydroxy-2,4-dimethylpentanal", "3-hydroxy-2,4,4-trimethylpentanal"],
    4: ["3-hydroxy-2,2-dimethylpropanal", "3-hydroxy-2,2-dimethylbutanal", "3-hydroxy-2,2-dimethylpentanal", "3-hydroxy-2,2,4-trimethylpentanal", "3-hydroxy-2,2,4,4-tetramethylpentanal"]
  };
  // the carbon atoms of the taker beyond the old C=O carbon atom at (-0.866, 0), and those on the alpha carbon of the giver at (0, -0.5)
  var FAR = [[], [], [[-2.598, 0]], [[-2.598, 0], [-1.732, -1.5]], [[-2.598, 0], [-2.232, -1.366], [-1.232, -1.366]]];
  var SIDE = [[], [], [[0, -1.5]], [[-0.5, -1.366], [0.5, -1.366]], []];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.first, b = v.second, g = a === b ? [a] : [a, b];
      var n = g.filter(function (k) { return FREE[k - 1] > 0; }).length * g.length;
      return { products: n, one: FREE[a - 1], two: FREE[b - 1], say: n === 4 ? "four" : n === 2 ? "two" : n === 1 ? "same" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", list = v.first === v.second ? [v.first] : [v.first, v.second], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var LEFT = 26, TOP = 40, wide = (W - LEFT - 6) / 2, high = (H - TOP - 6) / 2;
      function ink(hex) { return "fill:color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
      function text(x, y, word, style, turn) {
        out.push('<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="' + style + '"' + (turn ? ' transform="rotate(-90 ' + t.f2(x) + " " + t.f2(y) + ')"' : "") + ">" + word + "</text>");
      }
      function line(p, q, style) { out.push('<line class="line" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '" style="' + style + '"/>'); }
      function aldol(cx, cy, give, take) {
        function P(p) { return [cx + S * (p[0] + 0.55), cy - S * p[1]]; }
        var c3 = [-0.866, 0], c2 = [0, -0.5], c1 = [0.866, 0], c4 = [-1.732, -0.5], thin = "stroke-width:1.7", i;
        var takes = take > 1 ? [[c3, c4]].concat(FAR[take - 1].map(function (p) { return [c4, p]; })) : [], gives = [[c2, c1]].concat(SIDE[give - 1].map(function (p) { return [c2, p]; }));
        takes.forEach(function (b) { line(P(b[0]), P(b[1]), "stroke:" + TAKE + ";stroke-opacity:0.3;stroke-width:11;stroke-linecap:round"); });
        if (take === 1) out.push('<circle cx="' + t.f2(P(c3)[0]) + '" cy="' + t.f2(P(c3)[1]) + '" r="6" style="fill:' + TAKE + ';fill-opacity:0.3"/>');
        gives.forEach(function (b) { line(P(b[0]), P(b[1]), "stroke:" + GIVE + ";stroke-opacity:0.3;stroke-width:11;stroke-linecap:round"); });
        takes.concat(gives).forEach(function (b) { line(P(b[0]), P(b[1]), thin); });
        line(P(c3), P(c2), "stroke-width:3.6");
        line(P(c3), P([-0.866, 0.66]), thin);
        for (i = -1; i < 2; i += 2) line(P([0.866 + 0.08 * i, 0]), P([0.866 + 0.08 * i, 0.66]), thin);
        text(P([-0.866, 1])[0] + 5, P([-0.866, 1])[1] + 5, "OH", "font-size:13px;" + ink(RED));
        text(P([0.866, 1])[0], P([0.866, 1])[1] + 5, "O", "font-size:13px;" + ink(RED));
      }
      text(LEFT + wide * list.length / 2, 14, vi ? "cột: phân tử nhận" : "the column takes", "font-size:12px");
      list.forEach(function (k, i) {
        text(LEFT + wide * (i + 0.5), 32, NAMES[k - 1], "font-size:13px;" + ink(TAKE));
        text(18, TOP + high * (i + 0.5), NAMES[k - 1].replace("dimethyl", "di\u00admethyl"), "font-size:" + (k === 5 ? 11.5 : 13) + "px;" + ink(GIVE), true);
      });
      list.forEach(function (give, i) {
        list.forEach(function (take, j) {
          var x = LEFT + wide * j, y = TOP + high * i, cx = x + wide / 2, can = FREE[give - 1] > 0;
          out.push('<rect class="axis" x="' + t.f2(x + 2) + '" y="' + t.f2(y + 2) + '" width="' + t.f2(wide - 4) + '" height="' + t.f2(high - 4) + '" rx="4" style="fill:' + (can ? "none" : "#6B7280") + ';fill-opacity:0.16"/>');
          if (!can) { text(cx, y + high / 2 - 4, vi ? "không có H alpha:" : "no alpha hydrogen:", "font-size:13px"); text(cx, y + high / 2 + 14, vi ? "chỉ nhận, không cho" : "it cannot give", "font-size:13px"); return; }
          aldol(cx, y + 40, give, take);
          var name = ALDOLS[give][take - 1], cut = name.length > 26 ? name.indexOf("hydroxy-") + 8 : 0;
          if (cut) text(cx, y + high - 23, name.slice(0, cut), "font-size:12px");
          text(cx, y + high - 9, name.slice(cut), "font-size:12px");
        });
      });
      if (list.length === 1) text(LEFT + 1.5 * wide, TOP + high / 2, vi ? "một chất, một ô" : "one partner, one field", "font-size:13px");
      return out.join("");
    },
  };
})());
