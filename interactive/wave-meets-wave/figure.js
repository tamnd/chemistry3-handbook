/* P1, chapter 5: two waves from two slits 1600 nm apart and their sum in a direction; see figure.yaml. */
chbFigure("wave-meets-wave", (function () {
  var W = 400, H = 230, D = 1600, MUTED = "#6B7280", BLUE = "#1D4ED8";

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  // an approximate colour of the wavelength w in nm, as in figs/P1/_p1_05.py
  function colour(w) {
    var c = w < 440 ? [(440 - w) / 60, 0, 1] : w < 490 ? [0, (w - 440) / 50, 1] : w < 510 ? [0, 1, (510 - w) / 20] :
      w < 580 ? [(w - 510) / 70, 1, 0] : w < 645 ? [1, (645 - w) / 65, 0] : [1, 0, 0];
    return "#" + c.map(function (x) { return ("0" + Math.round(225 * Math.pow(x, 0.8)).toString(16)).slice(-2); }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var way = D * Math.sin(v.angle * Math.PI / 180), waves = way / v.w, half = Math.cos(Math.PI * waves);
      var bright = 100 * half * half;
      var say = v.angle === 0 ? "straight" : bright > 97 && waves > 0.5 ? "bright" : bright < 3 ? "dark" : "between";
      return { way: way, waves: waves, bright: bright, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], X0 = 150, X1 = 345, L = v.w * 0.1;
      function curve(y, amp, shift, attr, width) {
        var p = [], i, x;
        for (i = 0; i <= 130; i++) {
          x = X0 + (X1 - X0) * i / 130;
          p.push(t.f2(x) + "," + t.f2(y - amp * Math.cos(2 * Math.PI * ((x - X0) / L + shift))));
        }
        return '<polyline fill="none" stroke-width="' + width + '" ' + attr + ' points="' + p.join(" ") + '"/>';
      }
      // the two slits and the two rays
      var a = v.angle * Math.PI / 180, ya = 70, yb = 150, r = 92, x0 = 34, extra = (yb - ya) * Math.sin(a);
      out.push('<g stroke="' + MUTED + '" stroke-width="5"><line x1="34" y1="26" x2="34" y2="65"/><line x1="34" y1="75" x2="34" y2="145"/>' +
        '<line x1="34" y1="155" x2="34" y2="196"/></g>');
      [ya, yb].forEach(function (y) {
        out.push('<line stroke-width="1.6" ' + mix("stroke", colour(v.w)) + ' x1="' + x0 + '" y1="' + y + '" x2="' + t.f2(x0 + r * Math.cos(a)) +
          '" y2="' + t.f2(y - r * Math.sin(a)) + '"/>');
      });
      out.push('<line stroke="currentColor" stroke-width="4" x1="' + x0 + '" y1="' + yb + '" x2="' + t.f2(x0 + extra * Math.cos(a)) + '" y2="' +
        t.f2(yb - extra * Math.sin(a)) + '"/>');
      out.push('<line class="ref" x1="' + x0 + '" y1="' + ya + '" x2="' + t.f2(x0 + extra * Math.cos(a)) + '" y2="' +
        t.f2(yb - extra * Math.sin(a)) + '"/>');
      [42, 92, 170].forEach(function (y) { out.push('<line class="ref" x1="' + X0 + '" y1="' + y + '" x2="' + X1 + '" y2="' + y + '"/>'); });
      out.push(curve(42, 17, 0, mix("stroke", colour(v.w)), 1.8) + curve(92, 17, m.waves, mix("stroke", BLUE), 1.8));
      // the sum of cos(q) and cos(q + 2 pi s) is 2 cos(pi s) cos(q + pi s)
      out.push(curve(170, 34 * Math.cos(Math.PI * m.waves), m.waves / 2, 'stroke="currentColor"', 2.2));
      // what the eye sees at this place
      out.push('<rect x="362" y="' + 138 + '" width="26" height="64" fill="#161A22"/><rect x="362" y="138" width="26" height="64" fill="' +
        colour(v.w) + '" fill-opacity="' + t.f2(m.bright / 100) + '"/>');
      var vi = t.lang === "vi";
      out.push(text("lab", (X0 + X1) / 2, 222, vi ? "tổng của hai sóng" : "the sum of the two"));
      out.push(text("lab", 375, 222, vi ? "mắt thấy" : "you see"));
      out.push(text("lab", 40, 222, vi ? "hai khe" : "two slits"));
      return out.join("");
    },
  };
})());
