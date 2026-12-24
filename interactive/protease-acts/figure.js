/* O2, chapter 14: the five stops of a protease, with a mark on the road of energy. See figure.yaml. */
chbFigure("protease-acts", (function () {

  var W = 460, H = 280, TEAL = "#0F6868", BLUE = "#1D4ED8", BROWN = "#B45309", VIOLET = "#7C3AED", GREY = "#6B7280", BLACK = "#111827", RED = "#B91C1C";
  var STOPS = [0, 0.62, 0.12, 0.56, -0.12], HILLS = [1, 0.92, 0.9, 0.84], MOVES = ["A", "L", "A", "L"];    // heights drawn to show the idea

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function height(a) {                                                        // the road: half waves between the stops and the hills
    var k = Math.min(7, Math.floor(2 * a)), s = 2 * a - k, y = k % 2 ? [HILLS[(k - 1) / 2], STOPS[(k + 1) / 2]] : [STOPS[k / 2], HILLS[k / 2]];
    return y[0] + (y[1] - y[0]) * (1 - Math.cos(Math.PI * s)) / 2;
  }
  // A bond between two places, shorter at the ends with a letter.
  function bond(p, q, hex, a, b, double) {
    var dx = q[0] - p[0], dy = q[1] - p[1], n = Math.hypot(dx, dy), u = [dx / n, dy / n];
    return (double ? [-2.2, 2.2] : [0]).map(function (s) {
      return bar(p[0] + a * u[0] - s * u[1], p[1] + a * u[1] + s * u[0], q[0] - b * u[0] - s * u[1], q[1] - b * u[1] + s * u[0], hex, 1.9);
    }).join("");
  }
  function atom(p, s, hex, anchor) { return '<text class="lab" style="font-size:15px;fill:color-mix(in srgb, ' + hex + ' 78%, var(--ink, #1a1a1a))" x="' + p[0] + '" y="' + (p[1] + 5) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var k = Math.round(v.stop) - 1; return { holders: k % 2 ? 2 : 1, say: ["one", "two", "three", "four", "five"][k] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = Math.round(v.stop) - 1, out = [], path = [], k, x, C, O, foot = [58, 182], ends = [58, 224];
      function px(a) { return 236 + 51 * a; }
      function py(y) { return 192 - 108 * y; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k <= 48; k++) path.push(t.f2(10 + 4 * k) + "," + t.f2(222 + 3 * Math.sin(k / 4)));
      out.push('<path fill="' + VIOLET + '" fill-opacity="0.16" stroke="none" d="M' + path.join("L") + 'L202,264L10,264Z"/><polyline fill="none" stroke-width="1.8" ' + ink("stroke", VIOLET) + ' points="' + path.join(" ") + '"/>');
      out.push(text("lab", 58, 246, "serine"), text("lab", 162, 246, "histidine"));
      out.push(bond(foot, ends, BLACK, 0, 0));
      // The ring of histidine, with the proton that it holds at the stops 2 and 4.
      var ring = [0, 1, 2, 3, 4].map(function (i) { return [162 + 14 * Math.sin(1.2566 * i - 0.6283), 198 - 14 * Math.cos(1.2566 * i - 0.6283)]; });
      out.push('<polygon stroke-width="1.7" fill="none" ' + ink("stroke", BLACK) + ' points="' + ring.map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '"/>', bar(162, 212, 162, 224, BLACK, 1.7));
      out.push('<circle class="bg" cx="' + t.f2(ring[0][0]) + '" cy="' + t.f2(ring[0][1]) + '" r="7.5"/>', atom([ring[0][0], ring[0][1]], "N", BLUE));
      if (s % 2) out.push(atom([ring[0][0] - 4, ring[0][1] - 17], "H⁺", GREY));
      function acyl(c, flat) {                                                // R and the oxygen atom of the C=O; gives the place of the third partner
        out.push('<circle r="11" fill-opacity="0.35" fill="' + TEAL + '" cx="' + c[0] + '" cy="' + c[1] + '"/>');
        var r = [c[0] - 30, c[1] + (flat ? -17 : 17)], o = flat ? [c[0] + 30, c[1] - 17] : [c[0], c[1] - 35];
        out.push(bond(c, r, BLACK, 0, 9), atom(r, "R", BLACK), bond(c, o, BLACK, 0, 9, s % 2 === 0), atom(o, s % 2 ? "O⁻" : "O", RED));
      }
      function tail(c) {                                                      // the N-H and the second half of the chain
        var n = [c[0] + 30, c[1] + 17], r = [c[0] + 60, c[1]];
        out.push(bond(c, n, BROWN, 0, 9), atom(n, "N", BROWN), atom([n[0], n[1] + 14], "H", BROWN), bond(n, r, BROWN, 9, 10), atom(r, "R′", BROWN));
      }
      if (s === 0 || s === 4) {
        out.push(bond(foot, [88, 164], BLACK, 0, 9), atom([82, 164], "OH", RED, "start"));
        C = [104, 96];
        acyl(C, false);
        if (s === 0) tail(C); else out.push(bond(C, [134, 113], BLUE, 0, 9), atom([128, 113], "OH", BLUE, "start"));
      } else {
        C = [88, 129];
        O = [88, 164];
        acyl(C, s === 2);
        out.push(bond(foot, O, BLACK, 0, 9), atom(O, "O", s === 3 ? BROWN : BLUE), bond(C, O, BLACK, 0, 9));
        if (s === 1) tail(C);
        if (s === 2) out.push(atom([146, 66], "H₂N", BROWN, "end"), bond([140, 66], [170, 49], BROWN, 9, 10), atom([170, 49], "R′", BROWN));
        if (s === 3) out.push(bond(C, [118, 146], BLUE, 0, 9), atom([112, 146], "OH", BLUE, "start"));
      }
      out.push(text("lab", 106, 24, [vi ? "chuỗi nằm trong hốc" : "the chain in the pocket", vi ? "trạng thái giữa" : "the middle", vi ? "enzyme mang nhóm acyl" : "the acyl enzyme",
        vi ? "trạng thái giữa, với nước" : "the middle, with water", vi ? "đầu C mới" : "a new C end"][s]));
      path = [];
      for (k = 0; k <= 160; k++) path.push(t.f2(px(k / 40)) + "," + t.f2(py(height(k / 40))));
      out.push(line("axis", 222, 214, 222, 40), text("lab", 222, 28, vi ? "năng lượng" : "energy", "start"));
      out.push('<polyline fill="none" stroke-width="2.2" ' + ink("stroke", BLACK) + ' points="' + path.join(" ") + '"/>');
      MOVES.forEach(function (a, i) {
        x = px(i + 0.5);
        k = py(HILLS[i]) - 22;
        out.push('<rect x="' + t.f2(x - 8) + '" y="' + t.f2(k - 8) + '" width="16" height="16" rx="3" fill="' + (a === "A" ? BLUE : BROWN) + '" fill-opacity="' + (i < s ? 1 : 0.35) + '"/><text class="symbol" x="' + t.f2(x) + '" y="' + t.f2(k + 4.5) +
          '" font-size="12" fill="#FFFFFF" text-anchor="middle">' + a + "</text>");
        out.push(text("num", x, 230, (vi ? "màn " : "act ") + (i + 1)));
      });
      out.push('<circle r="7" cx="' + t.f2(px(s)) + '" cy="' + t.f2(py(STOPS[s])) + '" ' + ink("fill", TEAL) + "/>");
      out.push(text("lab", px(2), 254, vi ? "đường đi của phản ứng" : "the road of the reaction"));
      return out.join("");
    },
  };
})());
