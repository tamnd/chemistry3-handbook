/* O1, chapter 9: a walk over the map of shares. Five bromides, three kinds of partner; which ways are open, and the share of alkene where one was measured. */
chbFigure("map-walker", (function () {
  var W = 420, H = 250, IN = "#1D4ED8", GO = "#7C3AED", OUT = "#B45309", S = 26;
  /* carbon groups on the carbon atom with bromine, hydrogen atoms that can leave, the lines and the place of Br (bond length 1), and [share, temperature] or 0 for each partner */
  var B = [
    { c: 0, h: 0, l: [[0, 0, 1, 0]], br: [1, 0], m: [0, 0, 0] },
    { c: 1, h: 3, l: [[-0.87, -0.5, 0, 0], [0, 0, 0.87, -0.5]], br: [0.87, -0.5], m: [0, 0, [1, 55]] },
    { c: 1, h: 1, l: [[-1.73, 0, -0.87, -0.5], [-0.87, -0.5, 0, 0], [0, 0, 0.87, -0.5], [-0.87, -0.5, -0.87, -1.5]], br: [0.87, -0.5], m: [0, 0, [60, 55]] },
    { c: 2, h: 6, l: [[-0.87, -0.5, 0, 0], [0, 0, 0.87, -0.5], [0, 0, 0, 1]], br: [0, 1], m: [0, [5, 80], [79, 55]] },
    { c: 3, h: 9, l: [[-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1], [0, 0, 0, 1]], br: [0, 1], m: [0, [19, 25], [91, 25]] },
  ];
  var NAMES = ["bromomethane", "bromoethane", "1-bromo-2-methylpropane", "2-bromopropane", "2-bromo-2-methylpropane"];
  /* 0 closed by the carbon atom, 1 small with this partner, 2 open */
  function ways(b, p) {
    return [b === 5 ? 0 : p === 2 ? 1 : 2, b === 1 ? 0 : p === 3 ? 2 : 1, b < 4 ? 0 : p === 3 ? 1 : 2, b < 4 ? 0 : p === 3 ? 1 : 2];
  }
  function text(x, y, s, anchor, cls) { return '<text class="' + (cls || "lab") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = B[v.b - 1], m = q.m[v.p - 1], x = v.b === 1 ? 0 : m ? m[0] : null;
      return { c: q.c, h: q.h, x: x, t: m ? m[1] : null, open: ways(v.b, v.p).filter(function (w) { return w === 2; }).length,
        say: v.b === 1 ? "none" : m ? "measured" : v.b === 5 ? "cation" : v.p === 1 ? "exchange" : "slow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], q = B[v.b - 1], o = [88, 78];
      q.l.forEach(function (l) {
        var e = l[2] === q.br[0] && l[3] === q.br[1] ? 0.72 : 1;
        out.push('<line class="ink" x1="' + t.f2(o[0] + S * l[0]) + '" y1="' + t.f2(o[1] - S * l[1]) + '" x2="' + t.f2(o[0] + S * (l[0] + e * (l[2] - l[0]))) + '" y2="' + t.f2(o[1] - S * (l[1] + e * (l[3] - l[1]))) + '" stroke="currentColor" stroke-width="1.8"/>');
      });
      out.push('<text x="' + t.f2(o[0] + S * q.br[0]) + '" y="' + t.f2(o[1] - S * q.br[1] + 5) + '" text-anchor="middle" font-size="15" fill="' + OUT + '">Br</text>');
      out.push(text(o[0], 142, NAMES[v.b - 1], "middle", "num"));
      ["SN2", "E2", "SN1", "E1"].forEach(function (name, k) {
        var s = ways(v.b, v.p)[k], x = 214 + 100 * (k % 2), y = 24 + 54 * Math.floor(k / 2), c = k % 2 ? GO : IN;
        out.push('<rect x="' + x + '" y="' + y + '" width="88" height="42" rx="6" fill="' + (s === 2 ? c : "none") + '" stroke="' + c + '" stroke-width="1.4"' + (s === 2 ? "" : ' stroke-dasharray="4 4"') + (s === 0 ? ' opacity="0.45"' : "") + "/>");
        out.push('<text x="' + (x + 44) + '" y="' + (y + 18) + '" text-anchor="middle" font-size="14" fill="' + (s === 2 ? "#FFFFFF" : c) + '">' + name + "</text>");
        out.push('<text x="' + (x + 44) + '" y="' + (y + 34) + '" text-anchor="middle" font-size="11.5" fill="' + (s === 2 ? "#FFFFFF" : c) + '">' + (s === 2 ? (vi ? "mở" : "open") : s === 1 ? (vi ? "nhỏ" : "small") : vi ? "đóng" : "closed") + "</text>");
      });
      var X0 = 20, X1 = 400, y = 178, x = m.x === null ? X1 : X1 - (X1 - X0) * m.x / 100;
      out.push(text(X0, 170, vi ? "sản phẩm thế" : "exchange", "start", "num"), text(X1, 170, "alkene", "end", "num"));
      if (m.x === null) {
        out.push('<rect x="' + X0 + '" y="' + y + '" width="' + (X1 - X0) + '" height="34" fill="none" stroke="#6B7280" stroke-width="1.4" stroke-dasharray="5 5"/>');
        out.push(text(W / 2, y + 22, vi ? "chưa có số kiểm chứng được" : "no number that we could check", "middle", "num"));
      } else {
        out.push('<rect x="' + X0 + '" y="' + y + '" width="' + t.f2(x - X0) + '" height="34" fill="' + IN + '"/><rect x="' + t.f2(x) + '" y="' + y + '" width="' + t.f2(X1 - x) + '" height="34" fill="' + GO + '"/>');
        [[(X0 + x) / 2, 100 - m.x], [(x + X1) / 2, m.x]].forEach(function (r) {
          if (r[1] > 8) { out.push('<text x="' + t.f2(r[0]) + '" y="' + (y + 23) + '" text-anchor="middle" font-size="14" fill="#FFFFFF">' + t.num(r[1], 0) + " %</text>"); }
        });
        out.push(text(W / 2, 236, m.t === null ? (vi ? "theo cấu trúc" : "from the structure") : (vi ? "đo ở " : "measured at ") + m.t + " °C", "middle", "num"));
      }
      return out.join("");
    },
  };
})());
