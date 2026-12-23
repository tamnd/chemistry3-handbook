/* A2, chapter 5: a window over the spectrum of liquid ethanol; see figure.yaml. The numbers are the light that is left, in 99 steps, from 600 to 4000 every 8. */
chbFigure("zone-window", (function () {
  var W = 460, H = 235, PURPLE = "#86198F", LIGHT = "807877757474737373737374757677798081838486878889898586929596979897937427538494979899999998989797969492888369501902053337231015466775788284858689909191919089888786858378717377757167646262656767614545545655535253545250586568718084889091929394959596969797979797989898989898989898989898989898979797989898989898989898989898989898989796949395979898989898989999999999999999999898989898989897979798989898989898989898989897969798989898989898989897979696969696959595959596959594939291919090909090899091919191919191909090908989888786858381807978777676767675747268646258545045403223202021242726242733352508041841566468707171717170686765636159565351474441383532292623201816141211100908070706060505050505060607080910111315171922252831354044485357626771757882848789919294959596979798989898989898989999999999999999999999999999999999999999999999999999989898989898979797";
  var ZONES = [["left", 4000, 2500], ["gap", 2500, 2300], ["triple", 2300, 2000], ["gap", 2000, 1820], ["middle", 1820, 1650], ["double", 1650, 1500], ["forest", 1500, 600]];
  var NAMES = { left: ["the left end: O-H, N-H, C-H", "đầu bên trái: O-H, N-H, C-H"], gap: ["between two zones", "giữa hai vùng"], triple: ["the triple bonds", "liên kết ba"],
    middle: ["the middle: C=O", "vùng giữa: C=O"], double: ["C=C and rings", "C=C và vòng"], forest: ["the forest", "khu rừng"] };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function light(i) { return Number(LIGHT.substr(2 * i, 2)) / 99; }
  function zone(at) { return ZONES.filter(function (z) { return z[2] <= at; })[0]; }
  function X(n) { return 20 + (4000 - n) / 3400 * 420; }
  function Y(l) { return 180 - 135 * l; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = zone(v.at), best = 9, at = 0, i;
      for (i = 0; 600 + 8 * i <= 4000; i++) if (600 + 8 * i >= z[2] && 600 + 8 * i <= z[1] && light(i) < best) { best = light(i); at = 600 + 8 * i; }
      return { deep: at, light: 100 * best, say: z[0] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", z = zone(v.at), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", i, a = X(z[1]), b = X(z[2]), g = ink("fill", "#6B7280");
      if (a > 20.5) out += '<rect fill-opacity="0.22" ' + g + ' x="20" y="38" width="' + t.f2(a - 20) + '" height="142"/>';
      if (b < 439.5) out += '<rect fill-opacity="0.22" ' + g + ' x="' + t.f2(b) + '" y="38" width="' + t.f2(440 - b) + '" height="142"/>';
      for (i = 0; 600 + 8 * i <= 4000; i++) d += (i ? "L" : "M") + t.f2(X(600 + 8 * i)) + " " + t.f2(Y(light(i)));
      out += '<path fill="none" stroke-width="1.6" ' + ink("stroke", PURPLE) + ' d="' + d + '"/>' + line("axis", 20, 180, 440, 180);
      for (i = 4000; i >= 1000; i -= 1000) out += line("axis", X(i), 180, X(i), 185) + text("num", X(i), 199, i);
      out += '<rect fill="none" class="axis" stroke-width="2.4" x="' + t.f2(a) + '" y="38" width="' + t.f2(b - a) + '" height="142"/>';
      out += text("num", Math.max(100, Math.min(360, (a + b) / 2)), 26, NAMES[z[0]][vi ? 1 : 0]);
      return out + text("num", 230, 222, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹");
    },
  };
})());
