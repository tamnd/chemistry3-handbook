/* P2, chapter 11: a cell that you take apart. Two beakers, two metal strips, a wire with a lamp and a salt bridge.
   Electrons are drawn in the wire only and ions in the liquid only. The minutes move the electrons along the wire and
   change the thickness of the strips, far more than in a real cell. The numbers come from the table in figure.yaml. */
chbFigure("cell-in-pieces", (function () {
  var W = 400, H = 226, F = 96485.33212, OHM = 110, TEAL = "#0F6868";
  var METAL = [null,
    { s: "Zn", z: 2, dG: -147.06, m: 65.38, c: "#8895A1", en: "zinc", vi: "kẽm", w: "#8895A1", k: 0.08 },
    { s: "Fe", z: 2, dG: -78.90, m: 55.845, c: "#6B5A55", en: "iron", vi: "sắt", w: "#9DB08A", k: 0.3 },
    { s: "Cu", z: 2, dG: 65.49, m: 63.546, c: "#A9623F", en: "copper", vi: "đồng", w: "#1F6FB8", k: 0.4 },
    { s: "Ag", z: 1, dG: 77.11, m: 107.8682, c: "#B9BEC4", en: "silver", vi: "bạc", w: "#8895A1", k: 0.08 }];
  var XL = 40, XR = 250, BW = 110, Y0 = 200, YL = 112, YW = 34;

  function volts(i) { return 1000 * METAL[i].dG / (METAL[i].z * F); }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  function rect(x, y, w, h, fill, more) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + fill + '"' + (more || "") + "/>";
  }
  function ion(x, y, s, q, fill) {
    return '<circle cx="' + x + '" cy="' + y + '" r="13" fill="' + fill + '" stroke="currentColor" stroke-width="0.7"/>' +
      '<text class="num" x="' + x + '" y="' + (y + 3.5) + '" text-anchor="middle" fill="#fff" style="fill:#fff;font-size:9px">' + s + '<tspan dy="-3" style="font-size:7px">' + q + "</tspan></text>";
  }
  function arrow(x1, y1, x2, y2, colour) {
    var a = Math.atan2(y2 - y1, x2 - x1), p = function (d) { return (x2 - 6 * Math.cos(a + d)).toFixed(1) + "," + (y2 - 6 * Math.sin(a + d)).toFixed(1); };
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + colour + '" stroke-width="1.3"/>' +
      '<polygon points="' + x2 + "," + y2 + " " + p(0.45) + " " + p(-0.45) + '" fill="' + colour + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = volts(v.right) - volts(v.left), on = v.bridge === 1 && v.left !== v.right;
      var giver = METAL[e > 0 ? v.left : v.right], amp = on ? Math.abs(e) / OHM : 0;
      return { volt: on ? e : 0, current: 1000 * amp, lost: 1000 * amp * v.time * 60 * giver.m / (giver.z * F),
        say: v.bridge === 0 ? "out" : v.left === v.right ? "same" : v.left === 1 && v.right === 3 && v.time === 0 ? "start" : e > 0 ? "right" : "left" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", L = METAL[v.left], R = METAL[v.right], on = m.current > 0, dir = m.volt > 0 ? 1 : m.volt < 0 ? -1 : 0;
      var d = dir * 7 * v.time / 60, tl = 16 - d, tr = 16 + d, xl = XL + 24, xr = XR + BW - 24, i, x;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(rect(XL, YL, BW, Y0 - YL, L.w, ' fill-opacity="' + L.k + '"'), rect(XR, YL, BW, Y0 - YL, R.w, ' fill-opacity="' + R.k + '"'));
      [XL, XR].forEach(function (b) { out.push('<path d="M' + (b - 5) + " " + (YL - 24) + "L" + b + " " + (YL - 18) + "V" + Y0 + "H" + (b + BW) + "V" + (YL - 18) + "L" + (b + BW + 5) + " " + (YL - 24) + '" fill="none" stroke="currentColor" stroke-width="1.4"/>'); });
      out.push(rect(xl - tl / 2, 74, tl, 112, L.c, ' stroke="currentColor" stroke-width="0.8"'), rect(xr - tr / 2, 74, tr, 112, R.c, ' stroke="currentColor" stroke-width="0.8"'));
      out.push('<path d="M' + xl + " 74V" + YW + "H" + xr + 'V74" fill="none" stroke="currentColor" stroke-width="1.2"/>');

      // the lamp, bright when a current runs
      if (on) out.push('<circle cx="200" cy="' + YW + '" r="20" fill="#E0A100" fill-opacity="' + (0.12 + 0.02 * m.current).toFixed(2) + '"/>');
      out.push('<circle cx="200" cy="' + YW + '" r="11" fill="' + (on ? "#F3D37A" : "#fff") + '" stroke="currentColor" stroke-width="1.2"/>',
        '<path d="M192.2 ' + (YW - 7.8) + "l15.6 15.6M192.2 " + (YW + 7.8) + 'l15.6 -15.6" stroke="currentColor" stroke-width="1"/>');

      // the electrons in the wire: they move with the minutes
      for (i = 0; i < 9; i++) {
        x = xl + 14 + ((i * 26 + (on ? dir : 0) * v.time * 7) % 234 + 234) % 234;
        if (x > 184 && x < 216 || x > xr - 6) continue;
        out.push('<circle cx="' + x.toFixed(1) + '" cy="' + YW + '" r="4.6" fill="' + TEAL + '"/>', '<path d="M' + (x - 2.6).toFixed(1) + " " + YW + 'h5.2" stroke="#fff" stroke-width="1.1"/>');
      }
      if (on) {
        out.push(arrow(200 - 74 * dir, 16, 200 - 40 * dir, 16, TEAL), text("lab", 200 - 57 * dir, 11, vi ? "electron" : "electrons", "middle", ' style="fill:' + TEAL + '"'));
        out.push(text("lab", xl - 16, 70, dir > 0 ? "\u2212" : "+"), text("lab", xr + 16, 70, dir > 0 ? "+" : "\u2212"));
      }

      // the bridge and the ions in it
      if (v.bridge) {
        out.push('<path d="M126 156V62H274V156H256V80H144V156Z" fill="#8895A1" fill-opacity="0.3" stroke="currentColor" stroke-width="1"/>', text("lab", 200, 95, vi ? "cầu muối" : "salt bridge"));
        out.push('<circle cx="176" cy="71" r="7.5" fill="#8F4FA8"/>', '<circle cx="224" cy="71" r="7.5" fill="#B08A00"/>',
          text("num", 176, 74.5, "+", "middle", ' style="fill:#fff"'), text("num", 224, 74.5, "\u2212", "middle", ' style="fill:#fff"'));
        if (on) out.push(arrow(176 + 9 * dir, 71, 176 + 20 * dir, 71, "currentColor"), arrow(224 - 9 * dir, 71, 224 - 20 * dir, 71, "currentColor"));
      } else {
        out.push(text("lab", 200, 130, vi ? "không có cầu" : "no bridge"));
        if (v.left !== v.right) for (i = 0; i < 3; i++) out.push(text("lab", XL + 90, 130 + 20 * i, m0(1)), text("lab", XR + 20, 130 + 20 * i, m0(-1)));
      }
      function m0(side) { return volts(v.right) > volts(v.left) === (side > 0) ? "+" : "\u2212"; }

      // the ions at the two metals
      var qL = L.z === 2 ? "2+" : "+", qR = R.z === 2 ? "2+" : "+";
      out.push(ion(XL + 66, 176, L.s, qL, L.c), ion(XR + 44, 176, R.s, qR, R.c));
      if (on) out.push(dir > 0 ? arrow(XL + 36, 176, XL + 50, 176, "currentColor") : arrow(XL + 51, 176, XL + 37, 176, "currentColor"),
        dir > 0 ? arrow(XR + 60, 176, XR + 74, 176, "currentColor") : arrow(XR + 74, 176, XR + 60, 176, "currentColor"));
      out.push(text("lab", XL + BW / 2, Y0 + 16, vi ? L.vi : L.en), text("lab", XR + BW / 2, Y0 + 16, vi ? R.vi : R.en));
      return out.join("");
    },
  };
})());
