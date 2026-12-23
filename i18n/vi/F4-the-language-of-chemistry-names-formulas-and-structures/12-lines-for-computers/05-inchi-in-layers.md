---
title: Một cái tên gồm nhiều lớp
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/05-inchi-in-layers.md
source_hash: 23ea8d50
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người đi tìm caffeine trên nhiều trang web và gom được ít nhất sáu dòng khác nhau [@inchifaq2026]. Không phải vì ai đó mệt mà gõ nhầm. Dòng nào cũng do một chương trình viết ra, và chương trình ấy viết cho mỗi phân tử một dòng duy nhất, dù ai vẽ. Có điều các chương trình là của những hãng khác nhau, và mỗi hãng làm việc ấy theo cách của mình.

Bạn biết chỗ khó này từ Mục 12.1. Hai người đánh số các nguyên tử của một phân tử theo hai cách, thế là hai danh sách trông khác nhau. Làm sao họ biết được mình có cùng một phân tử? Một cách là so hai danh sách từng nguyên tử một, đến khi mỏi mắt thì thôi. Có một cách hay hơn: để một quy tắc chọn ra một danh sách trong mọi danh sách có thể có. Nếu ai cũng dùng cùng một quy tắc thì ai cũng được cùng một danh sách, và chỉ cần nhìn qua là biết.

## Một quy tắc chọn một danh sách {#sec:smi-pick}

Hãy thử với ethanol và sáu cách đánh số của nó. Quy tắc thứ nhất của chúng ta là *carbon trước oxygen*. Thế thì oxygen phải là nguyên tử 3, và còn lại hai cách. Quy tắc thứ hai là *nguyên tử ít láng giềng hơn đứng trước*. Carbon của nhóm $\ce{CH3}$ có một láng giềng, carbon ở giữa có hai. Vậy nhóm $\ce{CH3}$ là nguyên tử 1, và danh sách liên kết là 1 và 2, 2 và 3. Không ai phải chọn gì cả.

Với ethanol, hai quy tắc là đủ, còn phân tử lớn hơn thì cần nhiều hơn. Ở aspirin, sau hai quy tắc đầu vẫn còn nhiều nguyên tử ngang nhau, và chương trình phải nhìn đến láng giềng của các láng giềng. Tập F9 cho biết người ta làm việc ấy thế nào mà không phải thử cả sáu tỉ cách đánh số. Điều quan trọng ở đây là các số do chính cấu tạo của phân tử sinh ra. Bạn không chọn chúng, và tên chất cũng không. @fig:smi-who cho thấy chỗ khác nhau ở caffeine.

::: figure fig:smi-who {fig=f4-12-who-numbers-the-atoms width=1}
Caffeine với hai bộ số. Bên trái là các số của vòng trong tên 1,3,7-trimethylpurine-2,6-dione. Bên phải là các số mà chương trình InChI đặt.
:::

Năm 2000, IUPAC và viện tiêu chuẩn của Mỹ, NIST, bắt đầu làm một quy tắc như thế cho cả ngành hoá học [@heller2015]. Kết quả là International Chemical Identifier, nghĩa là "mã nhận dạng hoá chất quốc tế". Những người làm ra nó đọc tên viết tắt, InChI, là *in-chi* [@inchifaq2026].

::: definition def:smi-inchi (InChI) {lean="none: một mã do chương trình làm ra, theo những quy tắc dài cả một cuốn sách"}
**InChI** của một chất là một dòng chữ mà một chương trình làm ra từ cấu tạo của chất ấy. Quy tắc thì giống nhau với mọi người, và ai cũng được dùng chương trình miễn phí. Dòng bắt đầu bằng `InChI=1S/`, nghĩa là phiên bản 1 ở dạng chuẩn. Sau đó là các lớp, cách nhau bằng dấu gạch chéo, và mỗi lớp thêm một loại thông tin.
:::

@fig:smi-one có bốn dòng của ethanol từ Mục 12.2. Chúng đi vào chương trình, và đi ra chỉ có một InChI.

::: figure fig:smi-one {fig=f4-12-one-structure-one-inchi width=1}
Bốn cách viết ethanol, và một InChI.
:::

InChI do máy tính làm ra cho máy tính. Không ai bắt bạn tự viết một InChI. Nhưng bạn đọc được nó, và thật thú vị khi thấy nó cần ít đến thế nào.

## Đọc từng lớp một {#sec:smi-layers}

::: example ex:smi-inchi-ethanol (Ba lớp của ethanol)
InChI của ethanol là `InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3`. @fig:smi-read tách nó ra.

*Công thức,* `C2H6O`. Nó còn cho biết các nguyên tử được đánh số thế nào: trước hết là mọi carbon, rồi các nguyên tố khác theo thứ tự trong công thức. Vậy nguyên tử 1 và 2 là carbon, nguyên tử 3 là oxygen. Hydrogen không có số.

*Các liên kết,* `c1-2-3`. Chữ c viết tắt từ *connections*, nghĩa là các chỗ nối. Nguyên tử 1 nối với nguyên tử 2, và nguyên tử 2 nối với nguyên tử 3.

*Các hydrogen,* `h3H,2H2,1H3`. Nguyên tử 3 mang một hydrogen, nguyên tử 2 mang hai, và nguyên tử 1 mang ba.

Ghép lại: $\ce{CH3-CH2-OH}$.
:::

::: figure fig:smi-read {fig=f4-12-inchi-read-ethanol width=1}
Mỗi lớp trong InChI của ethanol nói một điều về hình vẽ ở dưới nó.
:::

Những InChI dài hơn có thêm vài thói quen, mà bạn đều biết rồi. Ngoặc tròn là lối rẽ, như trong SMILES. Một số xuất hiện lần thứ hai thì khép một vòng, nên benzene có `c1-2-4-6-5-3-1`. Trong lớp hydrogen, `1-3H3` nghĩa là mỗi nguyên tử từ 1 đến 3 mang ba hydrogen.

Có một thứ mà bạn sẽ thấy thiếu. Hãy đọc acetic acid, `InChI=1S/C2H4O2/c1-2(3)4/h1H3,(H,3,4)`. Carbon 2 nối với carbon 1 và với hai oxygen 3 và 4. Liên kết đôi ở đâu?

Nó không có ở đó, và không InChI nào có dấu cho liên kết đôi [@inchifaq2026]. Bạn tìm ra nó bằng cách đếm. Carbon 1 có ba hydrogen và một láng giềng, nên đã đủ. Carbon 2 có ba láng giềng và không có hydrogen. Nó cần liên kết thứ tư, và chỉ một oxygen mới cho được. Hydrogen còn lại thì ở trên oxygen kia.

Trên oxygen nào? Lớp ấy viết `(H,3,4)`: một hydrogen chung cho nguyên tử 3 và 4. Không có hydrogen ấy thì hai oxygen giống hệt nhau, và trong nước nó cứ chuyển từ oxygen này sang oxygen kia mãi. Vì vậy InChI không chọn.

## Mỗi lớp loại đi một phần {#sec:smi-narrow}

Bây giờ bạn thấy được mỗi lớp để làm gì. Hãy lấy lần lượt các lớp của L-alanine, và mỗi lần lại hỏi còn bao nhiêu hình vẽ khớp. @fig:smi-cake cho biết số đếm.

::: figure fig:smi-cake {fig=f4-12-layers-of-an-inchi width=1 interactive=layer-by-layer}
InChI của L-alanine, `InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1`. Thêm mỗi lớp thì số hình vẽ khớp lại ít đi, đến khi còn một.
:::

Với công thức $\ce{C3H7NO2}$, bạn vẽ được 391 phân tử khác nhau, nếu nguyên tử nào cũng có số liên kết thường gặp. Chúng tôi đã đếm bằng một chương trình. Nhiều phân tử trong số đó không trụ nổi một giây trong bình, nhưng chúng vẫn là những hình vẽ có công thức ấy. Các liên kết kéo con số xuống còn 4. Các hydrogen để lại một, là alanine. Alanine có tay trái và tay phải, nên vẫn còn hai chất khớp, và các lớp cuối chọn một trong hai.

Các lớp cuối ấy rất ngắn, `/t2-/m0/s1`. Phần đầu nói rằng nguyên tử 2 là một tâm có tay và cho nó một dấu, ở đây là dấu trừ. D-alanine cũng có dấu ấy. Hai chất chỉ khác nhau ở phần tiếp theo, `/m0` cho ảnh này và `/m1` cho ảnh kia trong gương. Phần cuối, `/s1`, nói rằng tay đã biết rõ.

Một liên kết đôi có dấu của nó trong lớp `/b`. Dạng *E* của but-2-ene có `/b4-3+`, và dạng *Z* có `/b4-3-`.

::: pitfall
Các dấu `+` và `-`, cũng như `/m0` và `/m1`, tuỳ vào các số mà chương trình đặt cho các nguyên tử. Chúng không phải là một cách khác để viết R và S hay *E* và *Z* [@heller2015]. L-alanine là S và có `/m0`. Amino acid L-cysteine cũng có `/m0`, vậy mà nó là R.
:::

Một số chất cần những lớp mà alanine không có. Bảng này có mọi lớp mà bạn sẽ gặp trong cuốn sách này.

| Lớp | Nó thêm điều gì | Ví dụ |
|:---|:---|:---|
| không có chữ | công thức | `C2H6O` |
| `/c` | những nguyên tử nào nối với nhau | `c1-2-3` |
| `/h` | các hydrogen ở đâu | `h3H,2H2,1H3` |
| `/q` | điện tích của một phần | `q;+1` trong sodium acetate |
| `/p` | $\ce{H+}$ được thêm vào hay lấy đi | `p-1` trong acetate |
| `/b` | hai phía của một liên kết đôi | `b4-3+` |
| `/t`, `/m`, `/s` | tay | `t2-/m0/s1` |
| `/i` | các đồng vị khác | `i2D2,3D` |

Một lớp chỉ có mặt khi nó có điều để nói. Nếu nguồn của một công thức cấu tạo không ghi tay thì không có `/t`.

## Những điều nó cho qua {#sec:smi-lets-go}

Có những hình vẽ được InChI cố ý gộp lại làm một. @fig:smi-tautomers có hai hình như thế. Bên trái, hydrogen ở trên oxygen, bên phải nó ở trên nitơ. Trong dung dịch, nó đi từ chỗ này sang chỗ kia rồi trở lại, và không ai bán được cho bạn riêng dạng bên trái. Hai hình có chung một InChI, và lớp hydrogen của InChI ấy viết `(H,6,7)`: một hydrogen chung cho nguyên tử 6 và 7.

::: figure fig:smi-tautomers {fig=f4-12-tautomers-one-key width=1}
2-Hydroxypyridine và 2-pyridone. Hai hình vẽ và hai SMILES, nhưng một InChI.
:::

Chương trình làm như vậy với những trường hợp hay gặp, như các acid và những vòng kiểu này. Nó không làm thế với mọi hydrogen chuyển chỗ được [@inchifaq2026].

Chương trình cũng cắt mọi liên kết đến một kim loại. Với các muối thì điều này có ích, vì khi ấy có người vẽ sodium acetate với một vạch giữa Na và O cũng không sao. Mục 12.6 sẽ cho thấy cái hại của nó. Và có những thứ hoàn toàn không có InChI chuẩn: một chất dẻo gồm các mạch dài ngắn khác nhau, hay một phân tử ở riêng một cấu dạng nào đó [@inchifaq2026].

Có đi ngược từ InChI về hình vẽ được không? Được, và chương trình cũng làm được. Trong một phép thử với khoảng 39 triệu công thức cấu tạo, 99,95 phần trăm trở về đúng như ban đầu [@heller2015]. Vậy một InChI mô tả phân tử đầy đủ không kém gì SMILES. Bù lại, nó dài. InChI của L-alanine có 59 kí tự cho sáu nguyên tử, và chắc bạn chẳng muốn đọc nó cho ai qua điện thoại.

::: check chk:layers
1. InChI của methane là `InChI=1S/CH4/h1H4`. Vì sao nó không có lớp `/c`?
2. `InChI=1S/C2H6O/c1-3-2/h1-2H3` là phân tử nào?
3. Trong `InChI=1S/C3H6O/c1-3(2)4/h1-2H3` có một liên kết đôi. Nó ở giữa những nguyên tử nào? Chất ấy là gì?
4. Hai InChI giống nhau cho đến `/t2-`. Sau đó một cái viết tiếp `/m0/s1`, cái kia viết tiếp `/m1/s1`. Bạn biết gì về hai chất ấy?
5. Một nhà cung cấp đưa InChI của menthol không có các lớp `/t`, `/m` và `/s`. Trước khi đặt hàng, bạn nên hỏi điều gì?
:::
