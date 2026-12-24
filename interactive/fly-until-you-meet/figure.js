/* P4, chapter 7: one molecule and eight meetings in a window 1 micrometre wide; see figure.yaml. The way is blue, a meeting is purple and
   the eighth one is amber, as in figs/P4/p4-07-fly-until-you-meet.py. */
chbFigure("fly-until-you-meet", (function () {

  var W = 460, H = 236, K = 1.380649e-23, T = 298.15, SPEED = 474.7, SIDE = 200, X0 = 16, Y0 = 12;
  var WAY = [0.42, 1.21, 0.88, 2.35, 0.17, 0.66, 1.52, 0.80], TURN = [18, 131, 262, 335, 84, 190, 301, 40];      // in free paths, and in degrees
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function stroke(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function disc(x, y, r, hex, k, dash) {
    return '<circle r="' + r.toFixed(2) + '" cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" fill="' + hex + '" fill-opacity="' + k + '" stroke="' + hex + '" stroke-width="1.2"' + (dash ? ' stroke-dasharray="4 3"' : "") + "/>";
  }
  // the pieces of the way in the window, in nanometres from its middle; the last one ends at the edge if the molecule leaves
  function walk(path) {
    var x = 0, y = 0, out = [], i, dx, dy, k;
    for (i = 0; i < WAY.length; i++) {
      dx = WAY[i] * path * Math.cos(TURN[i] * Math.PI / 180); dy = WAY[i] * path * Math.sin(TURN[i] * Math.PI / 180);
      if (Math.max(Math.abs(x + dx), Math.abs(y + dy)) > 500) {
        k = Math.min(dx ? ((dx > 0 ? 500 : -500) - x) / dx : 9, dy ? ((dy > 0 ? 500 : -500) - y) / dy : 9);
        out.push([x, y, x + k * dx, y + k * dy, false]);
        break;
      }
      out.push([x, y, x + dx, y + dy, true]);
      x += dx; y += dy;
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var path = K * T / (Math.SQRT2 * Math.PI * v.d * v.d * 1e-18 * v.p * 1e5) * 1e9;
      var met = walk(path).filter(function (s) { return s[4]; }).length;
      return { path: path, often: SPEED / path, met: met, say: met === 0 ? "none" : met === 8 ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", way = walk(m.path), y = Y0 + SIDE + 9;
      function X(x) { return X0 + SIDE / 2 + x * SIDE / 1000; }
      function Y(u) { return Y0 + SIDE / 2 - u * SIDE / 1000; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + Y0 + '" width="' + SIDE + '" height="' + SIDE + '" fill="none" class="axis"/>');
      out.push(line("axis", X0, y, X0 + SIDE, y), line("axis", X0, y - 3, X0, y + 3), line("axis", X0 + SIDE, y - 3, X0 + SIDE, y + 3), text("num", X0 + SIDE / 2, y + 13, "1 µm"));
      way.forEach(function (s) { out.push(stroke(X(s[0]), Y(s[1]), X(s[2]), Y(s[3]), "#1D4ED8", 1.6)); });
      out.push(disc(X(0), Y(0), 3.2, "#334155", 1));
      way.forEach(function (s, i) { if (s[4]) out.push(disc(X(s[2]), Y(s[3]), 2.2, i === 7 ? "#B45309" : "#86198F", 1)); });
      [[vi ? "quãng đường tự do" : "free path", m.path < 1000 ? t.num(m.path, 0) + " nm" : t.num(m.path / 1000, 2) + " µm"], [vi ? "số cuộc gặp trong 1 ns" : "meetings in 1 ns", t.num(m.often, m.often < 1 ? 2 : 1)],
        [vi ? "số cuộc gặp trong khung" : "meetings in the window", t.num(m.met, 0) + (vi ? " trên 8" : " of 8")]].forEach(function (b, i) {
        out.push(text("num", 244, 34 + 44 * i, b[0], "start"), text("lab", 244, 52 + 44 * i, b[1], "start"));
      });
      [["#334155", vi ? "xuất phát" : "start"], ["#86198F", vi ? "một cuộc gặp" : "a meeting"], ["#B45309", vi ? "cuộc gặp thứ tám" : "the eighth meeting"]].forEach(function (b, i) {
        out.push(disc(249, 168 + 18 * i, 2.8, b[0], 1), text("num", 260, 172 + 18 * i, b[1], "start"));
      });
      return out.join("");
    },
  };
})());
