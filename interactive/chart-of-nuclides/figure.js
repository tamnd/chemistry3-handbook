/* P10, chapter 2: the map of the nuclides with a window that the reader moves; see figure.yaml. */
chbFigure("chart-of-nuclides", (function () {
  var W = 460, H = 300, S = 46, X0 = 218, Y0 = 16;
  /* one entry for each element from hydrogen on: the number of neutrons of its first nuclide, then one letter for each square:
     s lasts, b beta minus, c electron capture or a positron, a alpha, r something rarer, u no way in the table */
  var ROWS = [
    "0ssbrruu", "1ssrbrbrr", "1rrssbbrbr", "2acasbbbrbrr", "2rcrssbbbbrbrbrr", "2rcccssbbbbbbb-b", "3rrccssbbbbbbbbr", "3rrcccsssbbbbbbrr",
    "4uurrccsbbbbbbbbrbrb", "5rrcccsssbbbbbbbbbbrb", "6urrcccsbbbbbbbbbbbbrb", "6rrccccsssbbbbbbbbbbrbrb", "8rcccccsbbbbbbbbbbbbbbbb",
    "8ccccccsssbbbbbbbbbbbbbb", "10rcccccsbbbbbbbbbbbbbbb", "10rcccccsssbsbbbbbbbbbb-b", "12rrccccsbsbbbbbbbbbbbbbbb", "12rcccccscsbsbbbbbbbbbbbbb",
    "12r-rrccccsbsbbbbbbbbbbbbbbb", "14rcccccscsssbsbbbbbbbbbbbb", "17rrcccccsbbbbbbbbbbbbbb-b", "16rcccccccsssssbbbbbbbbbbbbbb",
    "19rccccccccsbbbbbbbbbbbbbbbb", "18ccccccccccsssbbbbbbbbbbbbubbb", "19cucccccccccsbbbbbbbbbbbbbbb-bb", "19rccccccccscsssbbbbbbbbbbbbbbbbbb",
    "21r-cccccccccsbbbbbbbbbbbbbbbbbbb", "20rcccccccccscsssbsbbbbbbbbbbbbbbbbbu", "24rrccccccccscsbbbbbbbbbbbbbbbbbb",
    "24rcccccccccscsssbbbbbbbbbbbbbbbbb", "28rcccccccccsbsbbbbbbbbbbbbbbbb", "27rccccccccccscsssbsbbbbbbbbbbbbbb", "30rcccccccccccsbbbbbbbbbbbbbbbbb",
    "29cccccccccccscsssbsbbbbbbbbbbbbbbb", "32rurcccccccccsbsbbbbbbbbbbbbbbbbb--b", "31cccccccccccscscsssbsbbbbbbbbbbbbbbbb",
    "35rrcccccccccccsbbbbbbbbbbbbbbbbbbbbb", "35cccccccccccscsssbbbbbbbbbbbbbbbbbbbb", "37rccccccccccccsbbbbbbbbbbbbbbbbbbbbbb",
    "37cccccccccccccsssbsbubbbbbbbbbbbbbbbbbb", "40ccccccccccccsbbbbbbbbbbbbbbbbbbbbbbbb", "39cccccccccccscsssssbbbbbbbbbbbbbbbbbbbbb",
    "42rccccccccccccbbbbbbbbbbbbbbbbbbbbbbbbb", "41rcuccccccccscsssssbsbbbbbbbbbbbbbbbbbbbbb", "44rcccccccccccccsbbbbbbbbbbbbbbbbbbbbbbbbb",
    "44ccccccccccccscsssbsbsbbbbbbbbbbbbbbbbbbbbb", "45rrcccccccccccccsbsbbbbbbbbbbbbbbbbbbbbbbb", "46ccccccccccccscscsssbsbbbbbbbbbbbbbbbbbbbb",
    "47rccccccccccccccccsbbbbbbbbbbbbbbbbbbbbbbbb", "49cccccccccccccscsssssssbsbsbbbbbbbbbbbbbbbb", "52rcccccccccccccccccsbsbbbbbbbbbbbbbbbbbbb",
    "52aaaaccccccccccccscscsssbbbbbbbbbbbbbbbubbb", "55arcccccccccccccccccsbbbbbbbbbbbbbbububbb", "54aaaaccccccccccccccscsssssbbbbbbbbbbbbbbbbbb",
    "57rrcccccccccccccccccccsbbbbbbbbbbbbbbbbbbb", "58ccccccccccccccccscccsssssbbbbbbbbbbbbbbbb", "60r--cccccccccccccccccccsbbbbbbbbbbbbbbbbbb",
    "63cccccccccccccccscccsbubbbbbbbbbbbbbbbb", "62r--cccccccccccccccccsbbbbbbbbbbbbbbbbbbbb", "65cccccccccccccccccssassbsbbbbbbbbbbbbbbb",
    "67cccccccccccccccccccbbbbbbbbbbbbbbbbbbb", "67cccccccccccccccscaaassbsbsbbbbbbbbbbbbbb", "67rrr-cccccccccccccccccacsbbbbbbbbbbbbbbbb",
    "70ucucccccccccccacacacsssssbsbbbbbbbbbbbb", "70r--cccccccucccccccccccccsbbbbbbbbbbbbbbb", "73cccccccccccccccacscscsssssbbbbbbbbbbbb",
    "73rrcccccccccccccccccccccccsbbbbbbbbbbbbb", "75ucuccccccaaccccccccscscsssbsbbbbbbbbbb", "75rrrccccccaaccccccccccccccsbbbbbbbbbbbb",
    "79cucccaaccccccccccccscsssssbsbbbbbbbbb", "78rrrcauaaacccccccccccccccccsbbbbbbbbbbbbb", "79u-uccaaccccccccccccccccacsssssbbrbbbbbbb",
    "82rraacaacccccccccccccccccccsbbbbbbbbbbbbb", "83caaaaccccccccccccccccccacsasbsbbbbubbbbbb", "84urracaccccccccccccccccccccsbbbbbbbubbbbbb",
    "85aaaaaaaccccccccccccccccccassssbsbbbbbbbbbbb", "87craaaacccccccccccccccccccccsbsbbbbbbbbbbbb", "87aaaaaaaaaaaccccccccccccccacscsssbsbbbbbbbbbb",
    "91rraaaauccccccccccccccccccccsbbbbbbbbbbbbb", "90aaaaaaaaaaccccccccccccccccscsssssbsbbbbbubbbbbb", "95raaacaccccaccccucccccccccccsbsbbbbbbbbbbbb",
    "96aaaaaaaaccccccccccccccccccacsssbbbbbbbbbbbb", "101araaaaaacccccccccccccccccababbbbbbbbbbbbb", "102aaaaaaaaaaacacccccccccaaaaaaaaaaabbbubbbbb",
    "106aaaaaaaaaaaccccccccccaaaaaaaabbbbbbbbbb", "107aaaaacaacaaacacacacaaaaaaaaababbbbbbbub", "110aaaaaaaaaaaaaaacaaaaaaaaabbbbbbbbbbbb",
    "113aaaaaaaaaaaaaaaaaaaaaaaababbbbbbbb", "116aaaaaaaaaaaaaaaaaaacabbbbbbbbbub", "117aaaaaaaaaaaaaaaaaaaaaaaababbbbbb",
    "120aaaaaaaaaaaaaaaaacccabbbbbbbb", "122aaaaaa-aaaaaaaacacaaaaababbbbbbbbbbbbb-bbb", "126aa-aaaaaacacccccccabbbbbbb", "134aaacccccacaaabababbb",
    "128a-----ac-cccccccccababbbbu", "137caacaccacaaaaaaabrb", "136ca-c-cccacccccaubbb-u", "138uarcacacacacaaaaabrbr", "141aaaacccuccccaaabbb",
    "141rraraaaacacacaararr", "143aaaacaccccccccarr", "146uaraaaacaarar-r", "149caaaaaaaarr-r-r", "149rrrrararara-r-r", "150aaaaaaaar--rrr-r",
    "152raaararrrr-a-a", "153aaauauaa--aaa-a---r", "155aaaaaaaaa-a-a-rr", "157a-a-a---aaara---a", "157a-aaa-a---a-rrra", "161a-a---aaara---a",
    "165a---araraa", "165a---aaaaa---a", "170raaaaac", "172aaaa", "174aaaau", "176aa", "176a"
  ];
  var SYMBOL = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split(" ");
  var FILL = { s: "#1F2328", b: "#7FA8F5", c: "#C4A3F2", a: "#F3C73C", r: "#8FBF9F", u: "#D9DCE1" };
  var SAY = { s: "stable", b: "beta", c: "capture", a: "alpha", r: "rare", u: "unnamed" };
  var STEP = { b: [1, -1], c: [-1, 1], a: [-2, -2] };
  var FIRST = ROWS.map(function (r) { return parseInt(r, 10); }), WAYS = ROWS.map(function (r) { return r.replace(/^\d+/, ""); });
  function way(z, n) {
    var w = z >= 1 && z <= 118 && n >= FIRST[z - 1] ? WAYS[z - 1].charAt(n - FIRST[z - 1]) : "";
    return w === "-" ? "" : w;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function above(m) { return String(m).replace(/\d/g, function (d) { return "⁰¹²³⁴⁵⁶⁷⁸⁹".charAt(+d); }); }
  function whole(x, y) {                  /* the whole map, one unit for each square: runs of one way in each row */
    var d = {}, out = "", z, r, k, a, w;
    for (z = 1; z <= 118; z += 1) {
      r = WAYS[z - 1];
      for (k = 0; k < r.length; k = a) {
        w = r.charAt(k);
        a = k + 1;
        while (a < r.length && r.charAt(a) === w) a += 1;
        if (w !== "-") d[w] = (d[w] || "") + "M" + (x + FIRST[z - 1] + k) + " " + (y - z - 1) + "h" + (a - k) + "v1.05h" + (k - a) + "z";
      }
    }
    for (w in d) out += '<path d="' + d[w] + '" fill="' + FILL[w] + '"' + (w === "s" ? ' style="fill:var(--ink, #1F2328)"' : "") + "/>";
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = way(v.protons, v.neutrons);
      return { mass: v.protons + v.neutrons, ratio: v.neutrons / v.protons, say: w ? SAY[w] : "empty" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var z0 = Math.min(Math.max(v.protons - 2, 1), 114), n0 = Math.min(Math.max(v.neutrons - 2, 0), 173), i, k, z, n, w, x, y, s, dx, dy, q, px, py;
      out += whole(8, 138);
      out += '<rect x="' + (8 + n0 - 1) + '" y="' + (138 - z0 - 6) + '" width="7" height="7" fill="none" stroke-width="1.8" ' + ink("stroke", "#C2410C") + "/>";
      out += text(8, 154, vi ? "neutron sang phải," : "neutrons to the right,", "start") + text(8, 170, vi ? "proton lên trên" : "protons upward", "start");
      s = [["s", vi ? "bền" : "lasts"], ["b", "β⁻"], ["c", vi ? "bắt electron, β⁺" : "electron capture, β⁺"], ["a", "α"], ["r", vi ? "kiểu hiếm hơn" : "something rarer"]];
      for (i = 0; i < 5; i += 1) {
        out += '<rect x="8" y="' + (184 + 22 * i) + '" width="14" height="14" fill="' + FILL[s[i][0]] + '" stroke="#6B7280" stroke-width="0.6"' + (i ? "" : ' style="fill:var(--ink, #1F2328)"') + "/>";
        out += text(29, 196 + 22 * i, s[i][1], "start");
      }
      for (i = 0; i < 5; i += 1) {
        out += text(X0 - 6, Y0 + S * (4.5 - i) + 5, String(z0 + i), "end") + text(X0 + S * (i + 0.5), Y0 + S * 5 + 17, String(n0 + i));
        for (k = 0; k < 5; k += 1) {
          z = z0 + i;
          n = n0 + k;
          w = way(z, n);
          x = X0 + S * k;
          y = Y0 + S * (4 - i);
          if (!w) continue;
          out += '<rect x="' + (x + 1) + '" y="' + (y + 1) + '" width="' + (S - 2) + '" height="' + (S - 2) + '" fill="' + FILL[w] + '"' + (w === "s" ? ' style="fill:var(--ink, #1F2328)"' : "") + "/>";
          out += text(x + S / 2, y + 17, above(z + n) + SYMBOL[z - 1], "middle", w === "s" ? ' fill="#FFFFFF" style="fill:var(--paper, #FFFFFF)"' : ' fill="#1F2328" style="fill:#1F2328"');
        }
      }
      x = X0 + S * (v.neutrons - n0);
      y = Y0 + S * (4 - v.protons + z0);
      out += '<rect x="' + x + '" y="' + y + '" width="' + S + '" height="' + S + '" fill="none" stroke-width="3" ' + ink("stroke", "#C2410C") + "/>";
      w = way(v.protons, v.neutrons);
      if (STEP[w]) {                      /* the arrow of the way: it ends in the square of the new nucleus, or at the edge of the window */
        q = STEP[w];
        px = x + S * 0.5;
        py = y + S * 0.72;
        dx = S * q[1];
        dy = -S * q[0];
        k = Math.sqrt(dx * dx + dy * dy);
        if (way(v.protons + q[0], v.neutrons + q[1]) && z0 + 5 > v.protons + q[0] && z0 <= v.protons + q[0] && n0 <= v.neutrons + q[1] && n0 + 5 > v.neutrons + q[1]) {
          s = [px + dx, py + dy];
          dx /= k;
          dy /= k;
          k = "M" + px.toFixed(1) + " " + py.toFixed(1) + "L" + s[0].toFixed(1) + " " + s[1].toFixed(1);
          k += "M" + (s[0] - 11 * dx + 6 * dy).toFixed(1) + " " + (s[1] - 11 * dy - 6 * dx).toFixed(1) + "L" + s[0].toFixed(1) + " " + s[1].toFixed(1) + "L" + (s[0] - 11 * dx - 6 * dy).toFixed(1) + " " + (s[1] - 11 * dy + 6 * dx).toFixed(1);
          out += '<path fill="none" stroke-width="6" stroke="#FFFFFF" style="stroke:#FFFFFF" d="' + k + '"/><path fill="none" stroke-width="2.6" stroke="#1F2328" style="stroke:#1F2328" d="' + k + '"/>';
          out += '<circle cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="4" fill="#1F2328"/>';
        }
      }
      out += text(X0 + S * 2.5, Y0 + S * 5 + 36, vi ? "số neutron" : "number of neutrons");
      return out;
    },
  };
})());
