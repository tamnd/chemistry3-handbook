/* S14, chapter 2: the same salt in three states between two plates, with a battery and a lamp. The numbers are in
   figure.yaml. The still twin is figs/S14/s14-02-solid-melt-solution.py. */
chbFigure("ions-that-walk", (function () {
  var W = 420, H = 270, X0 = 50, X1 = 370, TOP = 86, LOW = 256, PLUS = "#BE123C", MINUS = "#1D4ED8";
  function ink(more) { return 'stroke="#1a1a1a" style="stroke:var(--ink, #1a1a1a)" ' + (more || ""); }
  function ball(x, y, plus, r) {
    var s = 0.45 * r;
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + (plus ? PLUS : MINUS) + '" stroke="#fff" stroke-width="0.8"/>' +
      '<line x1="' + (x - s).toFixed(1) + '" x2="' + (x + s).toFixed(1) + '" y1="' + y.toFixed(1) + '" y2="' + y.toFixed(1) + '" stroke="#fff" stroke-width="2"/>' +
      (plus ? '<line x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + (y - s).toFixed(1) + '" y2="' + (y + s).toFixed(1) + '" stroke="#fff" stroke-width="2"/>' : "");
  }
  function water(x, y, turn) {
    var out = "", k, a;
    for (k = -1; k < 2; k += 2) {
      a = (turn + 52 * k) * Math.PI / 180;
      out += '<circle cx="' + (x + 7 * Math.cos(a)).toFixed(1) + '" cy="' + (y + 7 * Math.sin(a)).toFixed(1) + '" r="3.6" fill="#fff" stroke="#6B7280" stroke-width="0.8"/>';
    }
    return out + '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="5.6" fill="#C7CDD4" stroke="#6B7280" stroke-width="0.8"/>';
  }
  /* a water molecule moves out of the way of an ion */
  function aside(x, y, ions) {
    for (var k = 0; k < 3; k++) ions.forEach(function (q) {
      var dx = x - q[0], dy = y - q[1] || 0.5, d = Math.sqrt(dx * dx + dy * dy), need = q[2] ? 21 : 24;
      if (d < need) { x = q[0] + dx * need / d; y = q[1] + dy * need / d; }
      x = Math.min(X1 - 14, Math.max(X0 + 14, x));
      y = Math.min(LOW - 11, Math.max(TOP + 11, y));
    });
    return [x, y];
  }
  /* each ion of the melt and of the water keeps its own row, so that no ball runs over another one */
  function place(v, i, j, drift) {
    if (v.state === 1) return [X0 + 40 + 48 * j, TOP + 22 + 42 * i, (i + j) % 2 === 0];
    var plus = i % 2 === 0, step = v.state === 2 ? 60 : 200, shake = 3 * Math.sin(1.7 * i + 2.3 * j + 1.9 * v.time);
    var from = plus ? X1 - 26 - step * j - 11 * ((i * 5 + j * 3) % 3) : X0 + 26 + step * j + 11 * ((i * 7 + j * 2) % 3);
    return [from + (plus ? -1 : 1) * drift, TOP + 16 + 27.6 * i + shake, plus];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ions = v.state === 3 ? 6 : 24;
      return { ions: ions, walk: v.battery && v.state > 1 ? ions : 0, say: !v.battery ? "open" : ["solid", "melt", "water"][v.state - 1] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j, p, ions = [], drift = m.walk ? (v.state === 2 ? 9 : 30) * v.time : 0, lit = m.walk > 0;
      if (v.state === 3) out.push('<rect x="' + X0 + '" y="' + TOP + '" width="' + (X1 - X0) + '" height="' + (LOW - TOP) + '" fill="#7FB7E6" fill-opacity="0.22"/>');
      out.push('<path fill="none" stroke-width="1.6" ' + ink() + ' d="M' + X0 + " " + TOP + "V34H140M160 34H" + (v.battery ? "236" : "190M214 34H236") + "M272 34H" + X1 + "V" + TOP + '"/>');
      if (!v.battery) out.push('<line x1="190" y1="34" x2="211" y2="20" stroke-width="2" ' + ink() + "/>");
      out.push('<line x1="140" x2="140" y1="26" y2="42" stroke-width="4" ' + ink() + '/><line x1="160" x2="160" y1="18" y2="50" stroke-width="1.8" ' + ink() + "/>");
      out.push('<circle cx="254" cy="34" r="17" fill="' + (lit ? "#FFD84D" : "#6B7280") + '" stroke-width="1.6" ' + ink() + "/>");
      if (lit) for (i = 0; i < 8; i++) {
        p = i * Math.PI / 4;
        out.push('<line stroke="#C99700" stroke-width="2.4" x1="' + (254 + 21 * Math.cos(p)).toFixed(1) + '" y1="' + (34 + 21 * Math.sin(p)).toFixed(1) + '" x2="' + (254 + 28 * Math.cos(p)).toFixed(1) + '" y2="' + (34 + 28 * Math.sin(p)).toFixed(1) + '"/>');
      }
      [X0, X1].forEach(function (x) { out.push('<line stroke-width="6" ' + ink() + ' x1="' + x + '" x2="' + x + '" y1="' + (TOP - 6) + '" y2="' + LOW + '"/>'); });
      if (v.battery) out.push('<text class="lab" x="' + (X0 - 16) + '" y="' + (TOP + 14) + '" text-anchor="middle">\u2212</text><text class="lab" x="' + (X1 + 16) + '" y="' + (TOP + 14) + '" text-anchor="middle">+</text>');
      for (i = 0; i < (v.state === 1 ? 4 : 6); i++) for (j = 0; j < (v.state === 1 ? 6 : v.state === 2 ? 4 : 1); j++) ions.push(place(v, i, j, drift));
      if (v.state === 3) for (i = 0; i < 6; i++) for (j = 0; j < 7; j++) if ((i + j) % 2) {
        p = aside(X0 + 34 + 42 * j, TOP + 28 + 25 * i, ions);
        out.push(water(p[0], p[1], 50 * i + 80 * j));
      }
      ions.forEach(function (q) { out.push(ball(q[0], q[1], q[2], v.state === 1 ? (q[2] ? 14 : 20) : q[2] ? 10 : 13)); });
      return out.join("");
    },
  };
})());
