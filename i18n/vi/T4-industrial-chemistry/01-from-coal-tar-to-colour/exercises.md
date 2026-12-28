---
title: Bài tập
source: content/T4-industrial-chemistry/01-from-coal-tar-to-colour/exercises.md
source_hash: 57a79720
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần dữ liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Một tấn trong các bảng cũ là tấn dài, 1016 kg. Trong chương này bạn có thể coi nó là một tấn thường, trừ khi đề bài nói khác. Mọi bài tập đều làm trên giấy với các con số, và không ai cần đến một chất nào để làm chúng.

## Những bước đầu tiên

::: figure fig:tar-problem-thermometer {fig=t4-01-problem-thermometer width=1}
Nhiệt kế ở đỉnh một nồi chưng, trong lúc chưng cất một hỗn hợp chứa năm chất của nhựa than hoặc ít hơn. Đường cong là mô hình của một nồi chưng hoàn hảo, và hỗn hợp do chúng tôi tự nghĩ ra.
:::

::: exercise exr:tar-order-the-tar {level=1 kind=data}
Hãy dùng @fig:tar-tar-sorted-by-heat và @fig:tar-problem-thermometer.

- *(a)* Xếp năm chất này theo thứ tự rời một nồi chưng hoàn hảo: phenol, benzene, anthracene, toluene, naphthalene.
- *(b)* Ở mỗi bậc nằm ngang của đường cong, chất nào bay ra?
- *(c)* Chất nào trong năm chất không có trong hỗn hợp, hoặc đã không rời nồi chưng? Đường cong có cho bạn biết điều nào trong hai điều ấy là đúng không?
:::

::: exercise exr:tar-one-field {level=1 kind=computation}
Trong mùa vụ 1924-1925, Ấn Độ thuộc Anh có 99 300 acre chàm và thu được 18 700 hundredweight thuốc nhuộm. Một acre là 0,4047 ha, và một hundredweight là 50,80 kg.

- *(a)* Tính diện tích ra hecta và sản lượng ra tấn.
- *(b)* Một hecta cho bao nhiêu?
- *(c)* So sánh với mùa vụ 1894-1895 (@ex:tar-field). Diện tích còn lại mấy phần, và sản lượng còn lại mấy phần? Vì sao hai phần ấy không bằng nhau?
:::

::: exercise exr:tar-patent-tells {level=1 kind=context}
Một hãng xin bằng sáng chế cho một thuốc nhuộm vàng mới vào ngày 1 tháng 3 năm 2010, chỉ ở một nước. Hãng được cấp bằng, và sự bảo vệ kéo dài hai mươi năm kể từ ngày ấy. Với mỗi trường hợp trong năm trường hợp, hãy nói bằng sáng chế có ngăn được nó không, và vì sao.

- *(a)* Năm 2020, một hãng khác trong cùng nước làm thuốc nhuộm ấy và bán nó.
- *(b)* Năm 2020, một hãng ở một nước không có bằng sáng chế này làm thuốc nhuộm ấy và bán nó tại đó.
- *(c)* Năm 2020, một nữ sinh viên đọc bằng sáng chế và giải thích nó trên trang web của mình.
- *(d)* Năm 2031, một người bất kì làm thuốc nhuộm ấy.
- *(e)* Chủ bằng viết lên bao: "Đã được cấp bằng sáng chế, vì vậy an toàn cho da." Đó có phải là một lí do tốt không?
:::

::: exercise exr:tar-nitrogen {level=1 kind=computation}
Aniline là $\ce{C6H7N}$ và toluidine là $\ce{C7H9N}$. Hãy lấy khối lượng mol 12,011; 1,008 và 14,007 g/mol cho C, H và N.

- *(a)* Nitơ chiếm mấy phần khối lượng của aniline?
- *(b)* Còn của toluidine?
- *(c)* Một nhà hoá học năm 1856 có một cái chai ghi chữ "aniline". Trong đó có 14,3 phần trăm nitơ. Nếu trong chai chỉ có hai chất ấy thì toluidine chiếm mấy phần khối lượng?
:::

## Hai ý cùng một lúc

::: figure fig:tar-problem-log-paper {fig=t4-01-problem-log-paper width=1}
Giá của một đơn vị theo số đơn vị đã làm cho đến lúc ấy, trên giấy có các hệ số đều nhau. Năm điểm này do chúng tôi tự nghĩ ra.
:::

::: exercise exr:tar-fit-a-learning {level=2 kind=data}
Một nhà máy ghi lại giá của một đơn vị, tính bằng tiền gì cũng được (@fig:tar-problem-log-paper).

| Số đơn vị đã làm, $n$ | 1 | 10 | 100 | 1000 | 10 000 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Giá của đơn vị thứ $n$ | 500 | 260 | 118 | 64 | 31 |

- *(a)* Lấy logarit cơ số 10 của cả hai hàng, rồi tính độ dốc của đường thẳng khớp nhất.
- *(b)* Tỉ lệ học $r$ là bao nhiêu?
- *(c)* Đường thẳng ấy nói gì về đơn vị thứ 100 000?
- *(d)* Có người nói: "Vậy đơn vị thứ mười tỉ sẽ có giá 0,5." Hãy nêu hai lí do để nghi ngờ.
:::

::: figure fig:tar-problem-tar-chain {fig=t4-01-problem-tar-chain width=1}
Từ than đến benzene qua bốn cái hộp. Các tỉ lệ là các con số tròn của chúng tôi, gần với những con số trong các bảng cũ. Những dòng trống là của bạn.
:::

::: exercise exr:tar-oil-for-benzene {level=2 kind=computation}
Một nhà máy muốn có một tấn benzene (@fig:tar-problem-tar-chain). Than cho 6,2 phần trăm khối lượng của nó thành nhựa than, và nhựa than cho 3,0 phần trăm thành dầu nhẹ. Trong dầu nhẹ có 30 phần trăm là benzene, và một phần mười lượng benzene này mất đi trên đường.

- *(a)* Nhà máy cần bao nhiêu tấn dầu nhẹ, và đó là bao nhiêu mét khối nếu lấy 0,90 t/m³?
- *(b)* Bao nhiêu tấn nhựa than, và bao nhiêu mét khối nếu lấy 1,15 t/m³?
- *(c)* Bao nhiêu tấn than? So sánh với @ex:tar-coal-for-benzene.
- *(d)* Một người khéo léo giữ lại được phần mười bị mất. Khi ấy, với mỗi tấn benzene, bớt phải nung bao nhiêu than?
:::

::: exercise exr:tar-sum-finds-nothing {level=2 kind=derivation views=true}
Có người muốn *para*-xylene (xilen), một vòng benzene có hai nhóm $\ce{CH3}$ nằm đối diện nhau. Người ấy viết $\ce{C7H8 + CH4 -> C8H10 + H2}$ và nói: "Phép cộng đúng, vậy thế nào cũng thành công."

- *Kí hiệu:* hãy chứng tỏ rằng phép cộng đúng. Nó cũng đúng như thế cho bao nhiêu chất khác nhau có một vòng benzene?
- *Các hạt:* vẽ tất cả các chất ấy, và đánh dấu chất mà người kia muốn có.
- *Đường cong:* các alkane (ankan) $\ce{C8H18}$, $\ce{C10H22}$, $\ce{C12H26}$ và $\ce{C20H42}$ có 18, 75, 355 và 366 319 cách nối các nguyên tử của chúng lại với nhau [@wikipediaalkane2026]. Vẽ logarit của các số này theo số nguyên tử carbon. Ước lượng con số cho 16 nguyên tử carbon.
- *(d)* Hãy nói trong một câu: một kế hoạch tổng hợp cần điều gì mà một phép cộng nguyên tử không có?
:::

::: exercise exr:tar-blue-for-one-country {level=2 kind=estimation}
Nếu thuốc nhuộm quần jean của một nước lấy từ cây thì màu xanh của nước ấy cần bao nhiêu đất? Hãy lấy một nước có 100 triệu dân.

- *(a)* Ước lượng một người mua bao nhiêu chiếc quần trong một năm. Mỗi chiếc giữ từ 3 đến 12 gam chàm [@wikipediaindigo2026]. Mỗi năm nước ấy cần bao nhiêu tấn thuốc nhuộm?
- *(b)* Dùng năng suất của @ex:tar-field, 17,7 kg cho một hecta. Diện tích đất là bao nhiêu, và một hình vuông cùng diện tích có cạnh dài bao nhiêu?
- *(c)* Làm lại lần thứ hai, với 10 gam cho mỗi người trên thế giới trong @sec:tar-land-for-jeans. Trong hai con số, bạn tin con số nào hơn?
:::

::: figure fig:tar-problem-three-shapes {fig=t4-01-problem-three-shapes width=1}
Một khối lập phương, một quả cầu và một hình trụ cao bằng rộng. Cả ba có cùng bề rộng $d$. Bên cạnh chúng là một cái ống dài.
:::

::: exercise exr:tar-three-shapes {level=2 kind=derivation views=true}
Hãy nhìn các bình của @fig:tar-problem-three-shapes. Vỏ là toàn bộ bề mặt, kể cả đáy và nắp.

- *Kí hiệu:* hãy chứng tỏ rằng vỏ chia cho thể tích bằng $6/d$ đối với khối lập phương, quả cầu và hình trụ.
- *Đường cong:* tính phần vỏ cho mỗi lít của một hình trụ chứa 1 L, 10 L, 100 L, 1 m³ và 10 m³. Vẽ nó theo thể tích trên giấy có các hệ số đều nhau. Độ dốc là bao nhiêu?
- *Các hạt:* một phân tử ở giữa bình vừa nhận nhiệt từ một phản ứng. Phải có chuyện gì xảy ra thì nhiệt ấy mới ra được bên ngoài, và vì sao trong gian xưởng việc này lâu hơn?
- *(d)* Có người cho 10 m³ ấy vào một cái ống rộng 10 cm. Ống dài bao nhiêu, và bây giờ mỗi lít có bao nhiêu vỏ, không kể hai đầu? Bạn học được gì về hình dạng của một nhà máy?
:::

::: exercise exr:tar-check-a-sentence {level=2 kind=context}
*Kiểm tra một câu.* Một trang web về các nhà phát minh có năm câu sau. Trang web thì do chúng tôi tự nghĩ ra, còn những câu như thế thì có thật.

"(1) Năm 1856, một sinh viên tìm ra một thuốc nhuộm tím trong lúc đi tìm một thứ thuốc. (2) Anh không được ai giúp, và vài tuần sau thuốc nhuộm đã có trong cửa hàng. (3) Vậy một sự tình cờ may mắn đã tạo ra ngành công nghiệp hoá chất. (4) Nước Anh, nơi chuyện ấy xảy ra, dẫn đầu nghề thuốc nhuộm cho đến cuộc chiến năm 1914. (5) Rồi bột xanh năm 1897 kết thúc nghề buôn chàm từ cây, một nghề vất vả nhưng lương thiện."

Với mỗi câu, hãy nói nó đúng, sai hay đúng một nửa, và nêu mục hoặc con số nào quyết định điều đó. Rồi viết lại câu 3 sao cho bạn bảo vệ được nó.
:::

## Cho một buổi tối dài

::: exercise exr:tar-second-plant {level=3 kind=computation}
Hãng X bán một sản phẩm với giá 40. Hãng Y muốn bắt đầu. Đơn vị đầu tiên của Y tốn 100, và Y học với $r = 0{,}8$. Giá bán vẫn là 40.

- *(a)* Từ đơn vị thứ mấy trở đi, một đơn vị của Y tốn ít hơn số tiền nó mang về?
- *(b)* Lúc ấy Y đã lỗ bao nhiêu tiền? Đó là số tiền mà phải có ai đó cho Y vay.
- *(c)* Đến đơn vị thứ mấy thì Y lấy lại được tất cả?
- *(d)* Làm lại như thế với $r = 0{,}9$. Điều này có nghĩa gì với một nước muốn có ngành công nghiệp của riêng mình?
- *(e)* Hãng X đã làm 1000 đơn vị và học với cùng tỉ lệ, từ cùng một giá ban đầu. Khi Y bắt đầu, X có thể làm gì? Luật có nên cấm điều đó không?
:::

::: exercise exr:tar-six-things-battery {level=3 kind=context}
Hãy lấy loại pin lithium trong các thẻ K và L của @lab:tar-six-things.

- *(a)* Vẽ sáu thứ của @fig:tar-from-stain-to-industry cho năm 1976, và một lần nữa cho năm 1991. Tô đầy mỗi ô, để nó trống, hoặc đặt vào đó một dấu hỏi khi bạn không biết.
- *(b)* Giữa hai năm ấy, ô nào thay đổi nhiều nhất? Hãy nói điều gì bạn biết từ các tấm thẻ và điều gì bạn đoán.
- *(c)* Từ năm 1998 trở đi, mỗi lần gấp đôi thì giá giảm khoảng 19 phần trăm [@ritchie2026battery]. Về sau, điều này thay đổi ô nào trong sáu ô?
- *(d)* Có ô thứ bảy nào mà các thuốc nhuộm năm 1860 không có, còn một viên pin ngày nay thì cần không? Hãy nêu một lí do.
:::

::: exercise exr:tar-test-the-cause {level=3 kind=data}
Có người viết: "Sau năm 1914, đất trồng chàm tăng lên vì chiến tranh cần quân phục màu xanh, chứ không phải vì thiếu bột." Hãy dùng bảng của @lab:tar-end-of-a-crop.

- *(a)* Từ năm 1894 đến năm 1911, diện tích giảm 11,3 phần trăm mỗi năm. Hãy bắt đầu từ diện tích mùa vụ 1911-12, và tính xem nếu cứ giảm như thế thì mùa 1914-15 và mùa 1916-17 sẽ còn bao nhiêu.
- *(b)* So sánh với sổ sách. Diện tích mùa 1916-17 cao hơn đường ấy bao nhiêu lần?
- *(c)* Vì sao cái bảng này không phân định được giữa hai lí do?
- *(d)* Nêu ba loại sổ sách có thể phân định được. Với mỗi loại, hãy viết ra ý "quân phục" nói gì và ý "bột" nói gì, *trước khi* có ai nhìn vào sổ.
:::

::: exercise exr:tar-fence {level=3 kind=context}
Một phân tử thuốc nhuộm có ba chỗ trên vòng của nó, và mỗi chỗ mang được một trong ba nhóm. Mọi phân tử anh em ấy đều có màu đẹp. Một hãng muốn bảo vệ tất cả, và muốn trả tiền cho càng ít bằng sáng chế càng tốt. Giả sử một thẩm phán nói rằng bằng sáng chế cho một phân tử cũng ngăn được bất cứ ai thay đổi nó *chỉ ở một chỗ*.

- *(a)* Có bao nhiêu phân tử anh em?
- *(b)* Một bằng sáng chế che được bao nhiêu phân tử trong số đó? Hãy chứng tỏ rằng ba bằng thì không đủ.
- *(c)* Tìm năm bằng sáng chế che được tất cả. Viết mỗi phân tử bằng ba chữ số, chẳng hạn 000 hoặc 120.
- *(d)* Bốn bằng cũng không đủ, nhưng điều này cần một chứng minh dài hơn. Bạn sẽ làm gì để tự thuyết phục mình?
- *(e)* Hãng chỉ làm một phân tử trong số ấy và bán nó. Hàng rào của hãng có phải là một phần công bằng trong cuộc mặc cả của @def:tar-patent không?
:::

::: figure fig:tar-problem-town-lamps {fig=t4-01-problem-town-lamps width=1}
Một con phố, một nhà máy khí đốt và một cái hố. Các con số ở mũi tên là các con số tròn của chúng tôi.
:::

::: exercise exr:tar-town-lamps {level=3 kind=estimation}
Một thành phố có 10 000 ngọn đèn khí trên đường phố, khoảng bằng số đèn của Prague vào thập niên 1940 [@wikipediagaslighting2026]. Trong một năm, ánh sáng của những con phố ấy để lại bao nhiêu nhựa than?

- *(a)* Một ngọn đèn đốt khoảng 0,14 m³ khí trong một giờ, con số tròn của chúng tôi. Hãy ước lượng một ngọn đèn đường cháy bao nhiêu giờ trong một năm.
- *(b)* Một tấn than cho khoảng 280 m³ khí [@gardner1915, page 114]. Mỗi năm ánh sáng ấy cần bao nhiêu tấn than, và bao nhiêu nhựa than đi kèm? (@fig:tar-problem-town-lamps)
- *(c)* Cái hố cho lượng nhựa này lớn bao nhiêu? Hãy lấy 1,15 t/m³.
- *(d)* Trong đó có bao nhiêu benzene? Điều này nói gì về một nhà máy thuốc nhuộm muốn sống nhờ một thành phố?
- *(e)* Trong các con số của bạn, con số nào có thể sai nhiều lần nhất?
:::
