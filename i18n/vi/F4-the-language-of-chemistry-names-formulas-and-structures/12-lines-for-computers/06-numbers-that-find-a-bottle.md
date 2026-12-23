---
title: Những con số tìm ra một cái chai
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/06-numbers-that-find-a-bottle.md
source_hash: a47b9f10
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên một cái chai trong phòng thí nghiệm có ghi 58-08-2. Trang web của cửa hàng bán nó ghi RYYVLZVUVIJVGH-UHFFFAOYSA-N. Cả hai đều là caffeine, mà bạn có nhìn chúng cả ngày cũng chẳng thấy nitơ nào.

Các mã ở những mục trước mô tả một phân tử. Hai mã này trỏ tới nó, như số điện thoại trỏ tới một người. Không ai nhìn số điện thoại mà đoán được màu mắt của bạn. Người ta muốn nó ngắn, chỉ thuộc về một người, và báo cho biết khi bấm nhầm. Hai mã của chúng ta làm được những điều đó đến đâu?

## Một khoá có 27 kí tự {#sec:smi-key}

InChI thì tốt cho chương trình nhưng tệ khi tìm trên mạng. Trong một bộ sưu tập mười triệu chất, độ dài trung bình là 146 kí tự, và các công cụ tìm kiếm cắt rời dòng ấy ở mỗi dấu gạch chéo, mỗi dấu phẩy [@inchifaq2026]. Vì vậy từ năm 2007, InChI nào cũng có một dạng ngắn.

::: definition def:smi-inchikey (InChIKey) {lean="none: một mã do chương trình làm ra từ một mã khác"}
**InChIKey** là dạng ngắn của một InChI, do một chương trình làm ra. Nó luôn có 27 kí tự: 14 chữ cái in hoa, một dấu nối, 10 chữ cái in hoa, một dấu nối, rồi thêm một chữ cái. Trong chương này, chúng tôi gọi tắt là *khoá*.
:::

@fig:smi-key cho biết mỗi phần được làm từ đâu. 14 chữ cái đầu đến từ công thức, các liên kết và các hydrogen. Tám chữ cái tiếp theo đến từ mọi thứ còn lại, như tay, hai phía của liên kết đôi và đồng vị. Sau đó, S nói rằng InChI ấy là InChI chuẩn, còn A là phiên bản 1. Chữ cái cuối đếm $\ce{H+}$. Nó là N khi không thêm cũng không bớt, là M khi đã bớt một, và là O khi đã thêm một.

::: figure fig:smi-key {fig=f4-12-key-anatomy width=1}
Khoá của L-alanine và các phần của nó. Ở dưới là những lớp của InChI đã làm nên mỗi phần.
:::

Làm sao 14 chữ cái chứa được mọi công thức và mọi bộ liên kết? Chúng không chứa. Chương trình trộn dòng chữ của InChI cho đến khi ra một con số lúc nào cũng dài như nhau, rồi viết con số ấy bằng chữ cái. Cùng một dòng thì luôn cho cùng những chữ cái. Dòng chỉ khác đi một chút thì các chữ cái đã khác hẳn. Ethanol bắt đầu bằng LFQSCWFLJHTTHZ, còn propan-1-ol, chỉ thêm một $\ce{CH2}$, bắt đầu bằng BDERNNFJNOPAEC.

Không có đường về. Bạn làm được khoá từ một InChI, nhưng không chương trình nào làm được InChI từ một khoá. Nó chỉ có thể tra khoá trong một danh sách, như bạn tra một số điện thoại. Dấu vân tay cũng vậy: ngón tay để lại dấu, nhưng từ dấu không ai dựng lại được ngón tay.

::: example ex:smi-acetate (Một chữ cái cho một proton)
Acetic acid có khoá QTBSBXVTEAMEQO-UHFFFAOYSA-N. Ion acetate của nó có khoá QTBSBXVTEAMEQO-UHFFFAOYSA-M.

*So sánh.* 25 chữ cái đầu trùng nhau, hai dấu nối cũng thế, và chỉ chữ cái cuối khác. Trong bảng chữ cái, M đứng trước N, và M nghĩa là bớt một $\ce{H+}$.

*Đem ra dùng.* Bạn tìm số liệu về acetic acid, và một bảng ghi khoá có chữ M. Bảng ấy nói về ion, nên hãy cẩn thận: những con số như khối lượng mol và độ tan có thể là của một muối.
:::

Nhiều khoá có phần giữa giống nhau, UHFFFAOYSA. Trong bảng sáu mươi chất của chúng tôi, 49 chất có nó. Đó là kết quả khi chương trình không có gì để trộn, vì các lớp ghi tay và đồng vị đều trống. Vậy phần giữa này là một lời nhắn mà bạn đọc được: *không ghi tay*. @fig:smi-empty so ba khoá của alanine.

::: figure fig:smi-empty {fig=f4-12-empty-layer width=1}
Alanine không ghi tay, L-alanine và D-alanine. Các phần đầu trùng nhau. Phần giữa của khoá thứ nhất nói rằng nguồn đã không ghi tay.
:::

## Hai chuyện không hay với khoá {#sec:smi-chance}

Hai phân tử khác nhau có thể tình cờ trùng phần đầu của khoá. Khả năng ấy lớn đến đâu? 14 chữ cái chứa 65 bit, nên có $2^{65} = 3{,}7 \times 10^{19}$ phần đầu khác nhau. 119 triệu hợp chất của PubChem tạo thành khoảng $\frac{1}{2} \times (1{,}19 \times 10^{8})^2 = 7{,}1 \times 10^{15}$ cặp. Vậy số cặp trùng phần đầu mà ta dự tính là

$$\frac{\qty{7.1e15}{}}{\qty{3.7e19}{}} = \qty{1.9e-4}{}$$

Nghĩa là trong khoảng 5000 bộ sưu tập lớn như thế mới có một lần trùng. Những người trông nom chương trình đưa ra một con số tương tự, hơn 0,01 phần trăm một chút cho cả bộ sưu tập [@goodman2021]. @fig:smi-collisions cho thấy một bộ sưu tập phải lớn hơn bao nhiêu thì bạn mới cần lo.

::: figure fig:smi-collisions {fig=f4-12-collisions width=1}
Số cặp trùng phần đầu dự tính trong một bộ sưu tập. Trên cả hai trục, mỗi bước là gấp mười. Chấm tròn là bộ sưu tập PubChem.
:::

Vậy chuyện tình cờ không đáng lo. Cái đáng lo là những điều InChI cho qua, và cách người ta đã vẽ chất ấy.

::: example ex:smi-key-fails (Hai chất sinh đôi của platinum, một khoá)
Chương 4 có hai chất cùng công thức $\ce{[PtCl2(NH3)2]}$. Trong cisplatin, hai chloride là láng giềng của nhau, còn trong dạng *trans* chúng đứng đối diện (@fig:smi-twins). Chất thứ nhất là một thuốc, chất thứ hai thì không.

*Các khoá.* Chương trình cắt mọi liên kết đến platinum. Cái còn lại là một danh sách các mảnh: hai chloride, hai ammonia, một platinum. Danh sách ấy như nhau ở cả hai dạng, nên cả hai có khoá LXZZYRPGZAFOLE-UHFFFAOYSA-L.

*Bản ghi.* PubChem xếp dữ liệu theo cấu tạo. Trong cùng một bản ghi, bạn thấy số CAS của cả hai, 15663-27-1 cho dạng *cis* và 14913-33-8 cho dạng *trans* [@pubchem2026].

*Phải làm gì.* Với một phức chất, đừng tin riêng cái khoá. Hãy dùng tên có *cis* hoặc *trans*, cùng với số CAS.
:::

::: figure fig:smi-twins {fig=f4-12-platinum-twins width=1}
Hai chất có chung một khoá. Số CAS của chúng khác nhau.
:::

Cũng có trường hợp ngược lại. Iron(III) oxide (sắt(III) oxit), màu đỏ của gỉ sắt và của những nhà kho cũ, không có phân tử. Tinh thể của nó cứ nối tiếp mãi, mà chương trình nào cũng cần một hình vẽ. Người này vẽ sắt và oxygen có liên kết ở giữa, người kia vẽ các ion mang điện tích. @fig:smi-rust có hai khoá thu được, cho cùng một thứ bột đỏ.

::: figure fig:smi-rust {fig=f4-12-salt-with-two-keys width=1}
Hai hình vẽ iron(III) oxide và khoá của chúng. Thứ bột thì không biết người ta đã dùng hình nào.
:::

Bạn có thể tận mắt gặp chuyện này. Với bột màu xanh Prussia, PubChem và Wikipedia ghi hai khoá khác nhau (@fig:smi-prussian). Bên này coi mỗi cyanide là một ion có điện tích, bên kia đặt các điện tích lên sắt. Số CAS thì giống nhau ở cả hai trang.

::: figure fig:smi-prussian {fig=f4-12-prussian-blue-two-keys width=1}
Một bột màu trên hai trang web, cả hai được đọc vào tháng 12 năm 2026 [@pubchem2026; @wikipediaprussianblue2026].
:::

Vậy khi hai khoá trùng nhau, bạn có thể tin rằng hai hình vẽ trùng nhau. Khi chúng khác nhau, hãy xem hình vẽ rồi mới nói rằng hai chất khác nhau.

## Con số từ một sổ đăng kí {#sec:smi-cas}

Con số trên chai có nguồn gốc khác. Không chương trình nào làm ra nó từ một công thức cấu tạo. Từ năm 1965, một sổ đăng kí ở Mỹ, do Hội Hoá học Mỹ lập ra, cấp một số cho mỗi chất được đưa đến [@wikipediacas2026]. Chất đến sau nhận số tiếp theo [@cas2026]. Vậy hai số liền nhau chỉ cho biết rằng hai chất đã đến liền nhau. Ngày nay sổ ấy có hơn 300 triệu số [@cas2026].

::: definition def:smi-cas-number (Số CAS) {lean="none: một con số do sổ đăng kí cấp"}
**Số CAS** của một chất là số của nó trong sổ đăng kí của Chemical Abstracts Service. Nó có ba phần cách nhau bằng dấu nối: hai đến bảy chữ số, hai chữ số, và một chữ số kiểm tra.
:::

Sổ đăng kí có một cái lợi. Nó không cần công thức cấu tạo, nên một hợp kim, một chất dẻo hay một enzyme cũng có số được. Nó cũng có một cái bất tiện: bạn không tự tính ra số được. Bạn phải tra hoặc hỏi.

Chữ số cuối có mặt để bắt lỗi gõ, và @fig:smi-parts cho biết cách đếm để tính nó.

::: figure fig:smi-parts {fig=f4-12-cas-parts width=1}
Số CAS của caffeine. Chữ số kiểm tra đứng ở cuối bên phải, và vị trí của các chữ số khác được đếm từ phía ấy.
:::

::: example ex:smi-check-digit (Kiểm tra số của caffeine)
58-08-2 có thể là một số CAS không?

*Tách chữ số kiểm tra ra.* Đó là 2. Các chữ số còn lại là 5, 8, 0, 8.

*Đếm vị trí từ bên phải.* Vị trí 1 là chữ số 8, vị trí 2 là 0, vị trí 3 là 8 và vị trí 4 là 5.

*Nhân rồi cộng.* $1 \times 8 + 2 \times 0 + 3 \times 8 + 4 \times 5 = 52$.

*So sánh.* Chữ số cuối của 52 là 2, và đó đúng là chữ số kiểm tra. Vậy con số này có thể là số CAS. @fig:smi-wheel làm lại phép tính ấy trên một bánh xe có mười vạch, ở đó chỉ còn chữ số cuối là đáng kể.
:::

::: figure fig:smi-wheel {fig=f4-12-check-digit-wheel width=1 interactive=digit-tester}
Phép cộng cho 58-08-2, làm thành các bước trên một bánh xe mười vạch. Bước cuối dừng ở 2.
:::

Nhân với vị trí để làm gì? Nếu không nhân thì 58-08-2 và 85-08-2 có cùng một tổng, mà gõ đảo hai chữ số lại là lỗi các ngón tay rất hay mắc.

::: derivation der:smi-check-digit (Chữ số kiểm tra bắt được những lỗi nào) {lean="none: đếm số dư khi chia cho mười, ở đây làm bằng tay"}
*Sai một chữ số.* Có người viết một chữ số lệch đi $d$, ở vị trí $n$. Tổng thay đổi $n \times d$, và lỗi chỉ lọt qua khi số này là bội của mười. Không kể dấu, độ lệch $d$ nằm giữa 1 và 9.

- Ở các vị trí 1, 3, 7 và 9, không có $d$ nào làm cho $n \times d$ là bội của mười. Chữ số sai nào cũng bị bắt.
- Ở các vị trí 2, 4, 6 và 8, chỉ độ lệch 5 làm được, lên hoặc xuống. Trong chín chữ số sai có một lọt qua.
- Ở vị trí 5, mọi $d$ chẵn đều làm được: 2, 4, 6 hoặc 8. Trong chín chữ số sai có khoảng bốn lọt qua.
- Chữ số kiểm tra mà sai thì lần nào cũng bị bắt.

*Đổi chỗ hai chữ số liền nhau.* Chữ số $a$ ở vị trí $n + 1$ và chữ số $b$ ở vị trí $n$ đổi chỗ cho nhau. Trước đó chúng cho $(n + 1) a + n b$, bây giờ chúng cho $(n + 1) b + n a$. Hiệu là $a - b$. Không kể dấu, nó nhỏ hơn mười và khác không, nên lỗi nào kiểu này cũng bị bắt.

Còn một kẽ hở. Nếu chính chữ số kiểm tra đổi chỗ với chữ số ở vị trí 1, lỗi lọt qua khi hai chữ số ấy chênh nhau 5.
:::

::: example ex:smi-caught (Sáu mươi con số và mọi lỗi có thể có)
Khi dùng thật thì phép kiểm tra này tốt đến đâu? Chúng tôi cho một chương trình tạo ra mọi lỗi có thể có trong sáu mươi số CAS của bảng `f4-names`.

*Sai một chữ số.* Có 3324 cách viết sai một chữ số. Chữ số kiểm tra tìm ra 3036 cách, tức là 91 phần trăm.

*Đổi chỗ hai chữ số liền nhau.* Có 278 cách đổi chỗ hai chữ số liền nhau mà khác nhau. Nó tìm ra 272. Một trong sáu lỗi lọt qua là 69-72-7, salicylic acid, bị viết thành 69-77-2.

@fig:smi-errors cho biết lỗi lọt qua ở những vị trí nào.
:::

::: figure fig:smi-errors {fig=f4-12-which-errors-pass width=1}
Tất cả 3324 cách viết sai một chữ số trong sáu mươi số CAS, xếp theo vị trí của chữ số ấy. Phần đậm lọt qua phép kiểm tra.
:::

## Mã nào cho việc nào {#sec:smi-which}

Bây giờ bạn có bốn mã, và không mã nào hơn hẳn. @fig:smi-codes đặt chúng cạnh nhau.

::: figure fig:smi-codes {fig=f4-12-four-codes width=1}
Bốn mã của caffeine, và mỗi mã làm được gì.
:::

Một con số đúng cũng có thể nằm trên một trang sai. PubChem có một bản ghi của β-D-glucose, và khi chúng tôi đọc, số CAS đầu tiên trong danh sách của nó là 9001-37-0 [@pubchem2026]. Hãy cộng thử: 70, và chữ số kiểm tra là 0. Đó là một số CAS có thật. Nhưng nó là của glucose oxidase, một enzyme tác dụng lên glucose [@wikipediaglucoseoxidase2026]. Số của chính glucose, 492-61-5, đứng thứ hai trong danh sách. @fig:smi-wrong cho biết cách phát hiện: tra con số ở một nơi thứ hai và so công thức.

::: figure fig:smi-wrong {fig=f4-12-wrong-cas-in-a-record width=1}
Chữ số kiểm tra thì đúng mà chất thì sai. Phải xem một nguồn thứ hai mới thấy.
:::

Người ta dễ lẫn mã với chính chất ấy. @fig:smi-three-views đặt mỗi thứ về chỗ của nó. Bột ở trong lọ. Phân tử có 24 nguyên tử. Hình vẽ và các mã là những dấu trên giấy nói về nó.

::: figure fig:smi-three-views {fig=f4-12-three-views-line width=1}
Caffeine là bột, là phân tử, và là các mã.
:::

Cả mục này dồn lại thành một thói quen. Hãy dùng một mã để tìm cái chai, và dùng một mã khác loại để kiểm tra, như trong @fig:smi-shelf. Mã trỏ tới thì tìm nhanh. Mã mô tả thì cho bạn biết mình có tìm đúng thứ cần tìm không.

::: figure fig:smi-shelf {fig=f4-12-from-line-to-shelf width=1}
Từ một hình vẽ đến một cái chai, và đường về để kiểm tra.
:::

::: check chk:codes
1. Khoá của L-lactic acid là JVTAAEKCZFNVCJ-REOHCLBHSA-N, khoá của L-alanine là QNAYBMKLOCPYGJ-REOHCLBHSA-N. Hai phần giữa trùng nhau. Điều này cho bạn biết gì về hai chất?
2. Ammonia có khoá QGZKDVFQNNGYKY-UHFFFAOYSA-N. Khoá của ion ammonium là gì?
3. 7732-18-5 có thể là một số CAS không? Chất ấy chảy ra từ vòi nước nhà bạn.
4. Một nhãn ghi 50-87-2 cho aspirin. Số đúng là 50-78-2. Chữ số kiểm tra có tìm ra lỗi không?
5. Hai cửa hàng ghi cùng một số CAS cho một thứ bột trắng, mà khoá thì khác nhau. Hãy nêu một lí do vô hại.
:::
