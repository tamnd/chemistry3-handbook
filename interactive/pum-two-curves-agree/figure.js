/* T2, chapter 6: the curve of a pump and the curve of a pipe with a tank and a valve, and the flow at which they agree. */
chbFigure("pum-two-curves-agree", (function () {
  var W = 440, H = 290, L = 40, R = 278, FOOT = 238, TOP = 48, VMAX = 18, HMAX = 36, S = 5.6;

  function px(q) { return L + (R - L) * q / VMAX; }
  function py(h) { return FOOT - (FOOT - TOP) * h / HMAX; }
  function duty(v) { return Math.sqrt((32 - v.z) / (0.08 + v.c)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = duty(v);
      return { flow: q, head: 32 - 0.08 * q * q, say: v.z >= 26 ? "high" : v.c >= 0.36 ? "valve" : "agree" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, q = duty(v), h = 32 - 0.08 * q * q, a = "", b = "", end, tank, turn;
      [0, 12, 24, 32].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [0, 5, 10, 15].forEach(function (x) { out.push('<text class="num" x="' + t.f2(px(x)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + x + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 6) + "V" + FOOT + "H" + R + '"/>');
      end = Math.min(VMAX, Math.sqrt((HMAX - v.z) / v.c));
      for (i = 0; i <= 40; i++) {
        a += (i ? "L" : "M") + t.f2(px(VMAX * i / 40)) + " " + t.f2(py(32 - 0.08 * Math.pow(VMAX * i / 40, 2)));
        b += (i ? "L" : "M") + t.f2(px(end * i / 40)) + " " + t.f2(py(v.z + v.c * Math.pow(end * i / 40, 2)));
      }
      out.push('<path class="line" d="' + a + '"/><path class="path" d="' + b + '"/>');
      out.push('<path class="ref" d="M' + t.f2(px(q)) + " " + FOOT + "V" + t.f2(py(h)) + "H" + L + '"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(px(q)) + '" cy="' + t.f2(py(h)) + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "cột áp, m" : "head in m") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "lưu lượng, m³/h" : "flow in m³/h") + "</text>");
      out.push('<line class="line" x1="96" y1="16" x2="114" y2="16"/><text class="lab" x="119" y="20" text-anchor="start">' + (vi ? "bơm" : "pump") + "</text>");
      out.push('<line class="path" x1="166" y1="16" x2="184" y2="16"/><text class="lab" x="189" y="20" text-anchor="start">' + (vi ? "ống" : "pipe") + "</text>");
      tank = 222 - S * v.z;                                                   /* the foot of the tank; the pump stands at 226 */
      out.push('<line class="level" x1="296" y1="240" x2="434" y2="240"/>');
      out.push('<path class="line" d="M320 226H336V' + t.f2(tank - 6) + 'H352" stroke-width="4"/>');
      out.push('<rect class="fill-soft" x="352" y="' + t.f2(tank - 22) + '" width="50" height="22"/><path class="glass" d="M352 ' + t.f2(tank - 30) + "V" + t.f2(tank) + "H402V" + t.f2(tank - 30) + '"/>');
      out.push('<circle class="body" cx="312" cy="226" r="11"/><path class="fill-ink" d="M307 219L320 226L307 233Z"/>');
      if (v.z >= 5) {
        out.push('<path class="axis" d="M418 ' + t.f2(tank + 2) + "V226M414 " + t.f2(tank + 8) + "L418 " + t.f2(tank + 2) + "L422 " + t.f2(tank + 8) + 'M414 220L418 226L422 220"/>');
        out.push('<text class="lab" x="412" y="' + t.f2((tank + 226) / 2 + 6) + '" text-anchor="end">' + v.z + " m</text>");
      }
      turn = 80 * (v.c - 0.04) / 0.56;                                        /* the lid in the valve turns as C grows */
      out.push('<circle class="body" cx="376" cy="264" r="13"/><line class="path" x1="' + t.f2(376 - 11 * Math.cos(turn * Math.PI / 180)) + '" y1="' + t.f2(264 - 11 * Math.sin(turn * Math.PI / 180)) + '" x2="' + t.f2(376 + 11 * Math.cos(turn * Math.PI / 180)) + '" y2="' + t.f2(264 + 11 * Math.sin(turn * Math.PI / 180)) + '"/>');
      out.push('<text class="lab" x="356" y="268" text-anchor="end">' + (vi ? "van" : "valve") + "</text>");
      return out.join("");
    },
  };
})());
