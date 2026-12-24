---
title: Bài tập
source: content/A1-quantitative-analysis/10-colour-and-concentration/exercises.md
source_hash: 472db83f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một bức hình, hoặc các con số của người khác. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có một gợi ý ở phần lời giải. Một cây bút chì và một cái máy tính là đủ. Tất cả đều là phép tính và kế hoạch trên giấy, và không ai phải pha trộn gì cả.

## Những bước đầu tiên

::: exercise exr:bee-there-and-back {level=1 kind=computation}
Hãy đi dọc cây thước theo cả hai chiều.

1. Ba chất lỏng cho 79; 3,2 và 0,50 phần trăm ánh sáng đi qua. Độ hấp thụ của chúng là bao nhiêu?
2. Ba chất lỏng có độ hấp thụ 0,15; 0,75 và 2,2. Chúng cho bao nhiêu ánh sáng đi qua?
3. Trong sáu chất lỏng, bạn sẽ đo chất nào như nó đang có, và sẽ thay đổi chất nào trước đã?
:::

::: exercise exr:bee-three-filters {level=1 kind=computation}
Ba tấm lọc màu xám cho 50, 40 và 25 phần trăm ánh sáng đi qua. Bạn đặt cả ba vào một chùm sáng.

1. Ở cuối đường có bao nhiêu ánh sáng đi ra? Hãy tính một lần bằng các ánh sáng và một lần bằng các độ hấp thụ.
2. Tấm lọc nào đứng trước có quan trọng không?
3. Bạn muốn có đúng một phần mười ánh sáng, và được lấy hai trong ba tấm. Hai tấm nào?
:::

::: exercise exr:bee-iron-orange {level=1 kind=data}
Sắt(II) trong nước gần như không có màu. Với một phân tử trợ thủ, *o*-phenanthroline, nó trở thành đỏ cam. Sách của Harvey cho một đường chuẩn của nó, ở 510 nm và với $c$ tính bằng mg/L: $A = 0{,}0006 + 0{,}1817\,c$ [@harveyac21spec].

Một phòng thí nghiệm pha loãng một mẫu nước, từ 5,00 mL thành 25,0 mL, và đọc được $A = 0{,}482$ (tự đặt ra). Trong một lít nước ấy có bao nhiêu sắt? Con số 0,0006 có quan trọng gì ở đây không?
:::

## Hai ý cùng một lúc

::: exercise exr:bee-two-dyes {level=2 kind=computation}
Một dung dịch màu xanh lục có hai kim loại ở trong, chromium(III) và cobalt(II). Không ánh sáng nào chỉ thuộc về một trong hai. Vì vậy bạn đo ở hai bước sóng. Các hệ số và các số chỉ lấy từ một bài tập trong sách của Harvey [@harveyac21spec], và @fig:bee-problem-two-dyes vẽ chúng thành các thanh. Cuvette rộng 1 cm.

| | $\varepsilon$ của $\ce{Cr^3+}$ | $\varepsilon$ của $\ce{Co^2+}$ | $A$ của hỗn hợp |
| --- | ---: | ---: | ---: |
| 400 nm | 15,2 | 5,60 | 0,336 |
| 505 nm | 0,533 | 5,07 | 0,187 |

1. Hãy viết @eq:bee-sum cho mỗi bước sóng trong hai bước sóng. Có bao nhiêu số chưa biết?
2. Hãy giải hai phương trình.
3. Một người bạn chỉ đo ở 400 nm và nói: "Tất cả là chromium." Kết quả của bạn ấy lệch bao xa?
4. Vì sao 400 nm và 410 nm là một cặp tồi?
:::

::: figure fig:bee-problem-two-dyes {fig=a1-10-problem-two-dyes width=1}
Dùng cho @exr:bee-two-dyes. Phía trên: mỗi kim loại lấy hai ánh sáng mạnh đến đâu, tính bằng L/(mol cm). Phía dưới: số chỉ của máy cho hỗn hợp. Các con số từ [@harveyac21spec].
:::

::: exercise exr:bee-find-the-lie {level=2 kind=data}
@fig:bee-lie là một trang sổ ghi về chất màu vàng, trong một cuvette 1 cm ở 426 nm. Người viết đã kẻ một đường thẳng từ điểm đầu đến điểm cuối và đọc mẫu chưa biết từ đó.

1. Cột "độ hấp thụ" có gì lạ?
2. Trang này có một lời nói sai, và không ai cố ý nói thế. Từ nào sai?
3. Nồng độ của mẫu chưa biết là bao nhiêu? Người viết sai bao nhiêu phần trăm?
:::

::: figure fig:bee-lie {fig=a1-10-problem-lie-ten width=1}
Dùng cho @exr:bee-find-the-lie. Một trang sổ ghi. Các số chỉ được tính cho độ dốc 0,053 L/(mg cm).
:::

::: exercise exr:bee-old-colorimeter {level=2 kind=computation}
Với một máy so màu cũ, bạn so một dung dịch đã biết 40 mg/L với một mẫu. Trước đó bạn đã pha loãng mẫu, từ 10 mL thành 50 mL. Hai nửa hình tròn bằng nhau khi dung dịch đã biết dày 25 mm và mẫu đã pha loãng dày 32 mm.

1. Nồng độ trong chính mẫu ấy là bao nhiêu?
2. Mỗi độ sâu có thể lệch 1 mm (hãy coi đây là một độ không đảm bảo đo chuẩn). Độ không đảm bảo đo của kết quả là bao nhiêu?
3. Thang đo đọc được đến 0,1 mm. Mua một cái đọc được đến 0,01 mm thì có giúp gì cho bạn không?
:::

::: exercise exr:bee-blue-water {level=2 kind=estimation views=true}
Một cái cốc có 250 mL nước với một ít phẩm màu xanh lam E 133 ở trong. Nước nhạt đến mức bạn phải nhìn nó dọc theo một cái ống dài mới thấy màu: ở 630 nm, một ống 10 cm có $A = 0{,}10$. Hệ số là $\varepsilon = 129\,000$ L/(mol cm), và khối lượng mol là 792,84 g/mol.

1. *Điều bạn thấy.* Bao nhiêu ánh sáng đỏ đi qua được cái ống?
2. *Các hạt vi mô.* Trong cốc có bao nhiêu phân tử chất màu? Với mỗi phân tử ấy có bao nhiêu phân tử nước? (Một lít nước có 55 mol.) Hãy nói trong một câu bạn sẽ vẽ điều này thế nào.
3. *Các kí hiệu.* Khối lượng chất màu trong cốc là bao nhiêu? Cái cân nhà bếp của bạn có thấy được nó không?
:::

::: exercise exr:bee-beside-the-brown {level=2 kind=data}
Có người đã cho xanh methylene vào một dòng nước nâu để xem nước chảy đi đâu. Bạn muốn biết trong một cái chai có bao nhiêu chất màu. Bảng có độ hấp thụ của 10 µmol/L chất màu trong 1 cm, từ [@prahlmb], và độ hấp thụ của riêng nước nâu, do chúng tôi đặt ra.

| Bước sóng (nm) | 450 | 612 | 664 | 686 | 740 |
| --- | ---: | ---: | ---: | ---: | ---: |
| chất màu | 0,012 | 0,381 | 0,740 | 0,272 | 0,004 |
| nước nâu | 0,30 | 0,10 | 0,08 | 0,07 | 0,05 |

1. Ở mỗi bước sóng, màu nâu lớn bao nhiêu, tính bằng phần trăm của chất màu?
2. Bạn chỉ có cái chai và không có nước nâu sạch, nên không có mẫu trắng. Bạn lấy bước sóng nào, và kết quả sai đến đâu?
3. Bạn còn đọc cái chai ở 740 nm, và trừ con số này khỏi số chỉ ở bước sóng của bạn. Bây giờ bạn sai đến đâu? Bạn đã giả định gì về màu nâu?
:::

::: exercise exr:bee-good-enough {level=2 kind=context}
Một xưởng nhỏ làm một thứ nước uống màu xanh lam và không được cho vào đó quá 100 mg/L chất màu. (Giới hạn này do chúng tôi đặt ra.) Người đốc công so mỗi mẻ với một dung dịch đã biết, trong hai cái cốc bằng nhau, bằng mắt. Một lần so phân tán 8 phần trăm. Ông làm năm lần so và lấy trung bình.

1. Thứ hai: 88 mg/L. Ông có thể cho mẻ này xuất xưởng không?
2. Thứ ba: 97 mg/L. Còn bây giờ thì sao?
3. Có người muốn bán cho ông một cái máy phân tán 0,5 phần trăm. Với ngày nào trong hai ngày thì nó đáng giá tiền? Cái máy có thể làm sai điều gì mà con mắt thì không?
:::

::: exercise exr:bee-dichromate-share {level=2 kind=data}
Trong @lab:bee-five-strengths, tỉ phần của hai ion lấy từ báo cáo. Bây giờ hãy tự tính chúng. Trong một kilôgam của dung dịch đậm nhất có 100,713 mg $\ce{K2Cr2O7}$, với khối lượng mol 294,185 g/mol. Hằng số cân bằng, cho lượng chất tính bằng mol/kg, là
$$ K = \frac{[\ce{Cr2O7^2-}]}{[\ce{HCrO4^-}]^2} = \qty{32.9}{} \text{ kg/mol} . $$

1. Trong một kilôgam có bao nhiêu mol chromium? Hãy nghĩ đến công thức của muối.
2. Gọi $h$ là lượng $\ce{HCrO4^-}$. Hãy viết tổng chromium theo $h$ và $K$, rồi giải ra $h$.
3. Bao nhiêu phần trăm chromium nằm trong $\ce{Cr2O7^2-}$? Hãy làm như thế với dung dịch loãng nhất, 20,180 mg.
4. Muối đậm lên năm lần. Tỉ phần có lớn lên năm lần không?
:::

## Cho một buổi tối dài

::: exercise exr:bee-best-darkness {level=3 kind=derivation}
Một cái máy có cùng một sai số $\Delta T$ ở mọi độ tối. Hãy tìm độ hấp thụ mà ở đó sai số tương đối của nồng độ là nhỏ nhất, và làm theo ba cách:

1. bằng một cái bảng: tính $T \cdot A$ cho $A$ bằng 0,2; 0,4; 0,5; 0,6 và 0,8;
2. bằng một đạo hàm. Hãy viết $T = \mathrm{e}^{-x}$, và tìm giá trị lớn nhất của $x\,\mathrm{e}^{-x}$;
3. cho máy đếm photon, có sai số $\Delta T = k\sqrt{T}$. Chỗ tốt nhất dời đi bao xa?
:::

::: exercise exr:bee-how-dark-inside {level=3 kind=derivation}
Bạn mua một cái máy, và bạn muốn dùng nó đến $A = 2$ với sai số dưới 1 phần trăm của độ hấp thụ.

1. Hãy chứng tỏ rằng với một tỉ phần nhỏ của ánh sáng lạc, số chỉ thấp đi khoảng $0{,}434\,s\,(10^A - 1)$.
2. $s$ được phép lớn đến đâu? Máy cho độ hấp thụ nào khi bạn đặt một thứ màu đen vào nó?
3. Với $s = 1$ phần trăm, $A$ được phép lớn đến đâu với cũng yêu cầu 1 phần trăm ấy? Hãy thử bằng @eq:bee-stray.
:::

::: exercise exr:bee-half-and-half {level=3 kind=derivation}
Một chất màu là một acid yếu HA có hằng số $K_\mathrm{a}$, trong nước tinh khiết. Bạn đo ở một màu mà chỉ HA lấy.

1. Hãy chứng tỏ rằng đúng một nửa chất màu là HA khi nồng độ của nó là $c = 2K_\mathrm{a}$.
2. Với chất màu của @ex:bee-thin-a-dye, hãy tính tỉ phần của HA ở $c$ = 2, 5 và 10 theo đơn vị $10^{-5}$ mol/L. Đường của $A$ theo $c$ cong lên hay cong xuống?
3. Bây giờ một dung dịch đệm giữ $[\ce{H+}]$ ở $1{,}0 \times 10^{-5}$ mol/L. Tỉ phần của HA ở ba nồng độ là bao nhiêu? Đường ấy đã thay đổi thế nào, và việc đó tốn mất gì?
4. Có người có một dung dịch gốc với 0,010 mol/L chất màu. Anh ấy pha loãng nó một nghìn lần bằng nước tinh khiết, đọc độ hấp thụ, chia cho hệ số của HA rồi nhân với một nghìn. Anh ấy được gì?
:::

::: exercise exr:bee-sunglasses {level=3 kind=estimation}
Một cặp kính râm lấy 85 phần trăm ánh sáng. (Không kính râm nào được làm ra để nhìn vào mặt trời, dù nó tối đến đâu.) Từ con số 85, người ta sẽ chờ đợi một thế giới gần như đen. Nhưng đeo kính ấy, bạn vẫn đọc được báo trên ghế ở công viên.

1. Độ hấp thụ của cặp kính là bao nhiêu?
2. Giả sử một con mắt nhận ra một bước khi ánh sáng thay đổi 5 phần trăm. Trong cặp kính có bao nhiêu bước như thế? Trong một tấm lọc cho một phần nghìn đi qua thì có bao nhiêu?
3. Hãy giải thích trong ba câu vì sao "ít hơn 85 phần trăm" không trông như đã đi 85 phần trăm quãng đường đến màu đen. Thang nào của @fig:bee-ruler gần hơn với điều mà một con mắt kể lại?
:::

::: exercise exr:bee-plan-for-a-bend {level=3 kind=context views=true}
Bạn có một phẩm màu xanh lục, nước, các bình, một pipette, một cuvette 1 cm và một cuvette 2 cm, và một cái máy có khe chỉnh được ở 2 hoặc 20 nm. Đường của bạn bị cong ở trên $A = 1$. Hãy lập kế hoạch cho một buổi chiều với nhiều nhất sáu lần đọc nữa, và tìm ra vì sao.

1. Hãy viết sáu lần đọc thành một bảng, với dung dịch, cuvette và khe. Bạn làm lần nào trước, và vì sao?
2. Với mỗi nguyên nhân trong ba nguyên nhân, hãy vẽ điều bạn sẽ *thấy* trên tờ giấy có các điểm.
3. Với mỗi nguyên nhân, hãy nói trong một câu các *hạt vi mô* hoặc các photon làm gì.
4. Với mỗi nguyên nhân, hãy viết *công thức* giải thích nó. Với một trong ba nguyên nhân, chỉ một công thức trong chương này thì không đủ. Nguyên nhân nào?
:::
