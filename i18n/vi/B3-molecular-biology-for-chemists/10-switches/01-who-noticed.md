---
title: Ai đã nhận ra?
source: content/B3-molecular-biology-for-chemists/10-switches/01-who-noticed.md
source_hash: 53d25b2f
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1941, một thanh niên ở Paris tên là Jacques Monod nuôi vi khuẩn bằng hai loại đường cùng một lúc cho luận án của mình. Một đường cong trơn thì chẳng làm ai ngạc nhiên. Ông lại nhận được hai đường cong với một bậc ở giữa [@wikipediadiauxie2026].

## Hai loại đường, một khoảng nghỉ {#sec:swi-two-sugars}

::: figure fig:swi-two-sugars {fig=b3-10-two-sugars-one-curve width=1}
Các tế bào trong một cốc có đường nho và đường sữa. Lúc đầu chúng lớn nhờ loại thứ nhất, rồi chúng dừng lại, rồi chúng lớn nhờ loại kia. Đường cong được tính với những con số chúng tôi chọn cho trang này: nhân đôi trong 40 phút, nghỉ 40 phút, rồi nhân đôi trong 60 phút.
:::

Hãy nhìn cái bậc trong @fig:swi-two-sugars. Đường sữa có mặt ngay từ phút đầu, và các tế bào bỏ mặc nó ở đó. Khi đường nho hết, chúng dừng lại. *Trong một lúc dường như chẳng có gì xảy ra.* Rồi chúng lại lớn, lần này nhờ đường sữa. Trong khoảng nghỉ, các tế bào đã dựng nên một thứ mà trước đó chúng không có.

Chúng đã dựng nên gì? Đường sữa là một cặp gồm hai đường, galactose và glucose (@sec:swe-name). Muốn dùng nó, tế bào cần một enzyme cắt đôi cặp ấy. Chúng ta gọi nó là *enzyme tách đường*. (Tên của nó trong sách là β-galactosidase.) Tế bào còn cần một cánh cửa trên lớp vỏ của mình, vì đường sữa không tự chui qua được.

Vậy tế bào làm ra những protein này khi chúng có ích, còn những lúc khác thì hầu như không làm. Như thế đỡ tốn công. Nhưng đỡ tốn công chưa phải là lời giải thích. Những đồng xu không tự xếp loại chỉ vì xếp như thế thì tiện. *Phải có một phân tử nào đó khác đi khi có đường sữa.* Phân tử nào?

::: definition def:swi-gene-regulation (Sự điều hoà gen) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự điều hoà gen** là tất cả những gì trong tế bào quyết định một gen được chép thành RNA nhiều hay ít và sản phẩm của nó được làm ra bao nhiêu.
:::

## Ba gen xếp thành hàng {#sec:swi-three-genes}

Gen của enzyme tách đường không đứng riêng. Sau nó là gen của cánh cửa, rồi đến gen thứ ba, của một enzyme gắn nhóm acetyl lên những đường kiểu này. Phía trước chúng có một vùng khởi động, và polymerase chạy qua cả ba. Vậy là có một lời nhắn dài với ba văn bản [@wikipedialacoperon2026].

::: figure fig:swi-three-genes {fig=b3-10-three-genes-in-a-row width=1}
Ba gen vẽ đúng tỉ lệ, với một vùng khởi động ở phía trước. Gen của loại protein chặn chúng có 1080 chữ [@uniprotlaci2026]. Nó đứng bên cạnh và có vùng khởi động riêng. Chỗ mà protein này bám vào được vẽ quá rộng: nếu vẽ đúng tỉ lệ thì nó mảnh hơn nét vẽ.
:::

::: definition def:swi-operon (Operon) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Operon** là một nhóm gen xếp thành hàng, dùng chung một vùng khởi động và được chép thành một lời nhắn.
:::

Ba protein có 1024, 417 và 203 amino acid [@uniprotlacz2026; @uniprotlacy2026; @uniprotlaca2026], vậy các văn bản của chúng có 3072, 1251 và 609 chữ, không kể các từ kết thúc. Một công tắc ở phía trước điều khiển tất cả. Điều này rất thường gặp ở vi khuẩn. Trong tế bào của chúng ta, thông thường mỗi gen có vùng khởi động riêng.

::: example ex:swi-first-enzyme (Enzyme đầu tiên có thể xuất hiện sớm đến mức nào?)
Polymerase chép 40 đến 80 chữ trong một giây khi tế bào ở trạng thái tốt nhất. Một ribosome nối thêm khoảng 20 amino acid trong một giây [@bionumbersrates2026]. Enzyme tách đường có một văn bản 3072 chữ và 1024 amino acid.

Bản chép mất từ $3072/80 = 38$ đến $3072/40 = 77$ giây. Chuỗi mất $1024/20 = 51$ giây. Ở vi khuẩn, các ribosome bắt đầu đọc lời nhắn khi nó còn đang được viết, nên hai khoảng thời gian không cộng vào nhau. Chuỗi đầu tiên có thể xong *sau một phút hoặc hơn một chút*.

*Tính ngược lại.* Sau đó nó còn phải gấp lại, và bốn chuỗi phải gặp nhau. Nhưng ta thấy rằng "vài phút" là một cái giá phải chăng cho một tế bào mới chỉ có văn bản.
:::

## Ý tưởng năm 1961 {#sec:swi-idea}

François Jacob và Jacques Monod không nhìn thấy được bộ phận nào trong số này. Họ có những tế bào bị hỏng một thứ gì đó, và họ xem kết quả ra sao. Từ đó họ kết luận rằng phải có hai loại bộ phận. Loại thứ nhất là một *chất*: một thứ do một gen riêng làm ra, đi khắp tế bào và làm giảm hoạt động của ba gen. Loại kia là một *chỗ* trên DNA, nơi chất này tác động.

::: definition def:swi-repressor (Protein ức chế phiên mã) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Protein ức chế phiên mã** là một protein bám trên một đoạn DNA nhất định và nhờ thế giữ cho một gen không bị chép. Trong chương này chúng ta gọi ngắn gọn là *protein ức chế*.
:::

Vì sao nó chặn được? Chỗ của nó nằm ngay sau điểm bắt đầu của bản chép và lấn vào phần đất của vùng khởi động. Khi protein ức chế ở đó, polymerase không vào làm việc được. Đây không phải ổ khoá có lò xo tinh xảo. Nó là một chiếc ô tô đỗ chắn trước cửa ga ra.

Còn đường thì sao? Protein ức chế có một cái túi cho một phân tử đường nhỏ. Khi có đường trong túi, nó không còn giữ DNA nữa (@sec:swi-two-shapes). Vậy đây là danh sách những ai đã nhận ra:

- *đường* lấp đầy một cái túi;
- *protein ức chế* buông ra;
- *polymerase* thấy chỗ ấy trống và chép.

Không ai trong danh sách biết gì về thức ăn. Mỗi bên chỉ va vào, giữ và buông. **Tế bào không quyết định. Các phân tử của nó gắn vào nhau.**

## Nếu một bộ phận bị hỏng thì sao? {#sec:swi-broken}

Một hình dung tốt về một cỗ máy phải cho biết điều gì xảy ra khi một bộ phận hỏng. Hãy lấy tay che phía bên phải của @fig:swi-broken-parts và thử từng dòng một.

::: figure fig:swi-broken-parts {fig=b3-10-what-if-a-part-is-broken width=1}
Sáu trường hợp, và điều người ta thấy khi không có và khi có đường sữa.
:::

Hãy nhìn dòng 2 và dòng 3. Protein ức chế bị hỏng, hoặc chỗ của nó bị hỏng. Trong cả hai trường hợp, enzyme lúc nào cũng có, và nhìn từ bên ngoài thì hai tế bào giống hệt nhau. *Làm sao phân biệt một chất bị hỏng với một chỗ bị hỏng?*

Hãy cho tế bào thêm một mẩu DNA thứ hai với mọi bộ phận lành lặn. Nếu protein ức chế bị hỏng thì DNA thứ hai làm ra protein ức chế tốt. Nó đi khắp tế bào và bám vào cả hai chỗ, và công tắc lại hoạt động. Nếu chỗ bị hỏng thì DNA thứ hai không giúp được gì. Protein ức chế tốt vốn vẫn luôn có đó. Nó không có gì để bám vào, và operon hỏng cứ chạy tiếp. *Cái gì đi lại được thì có thể thay từ nơi khác. Một chỗ thì không.* Bằng lập luận này, trên giấy và với một bảng kết quả, Jacob và Monod đã tách hai loại bộ phận ra khỏi nhau [@wikipedialacoperon2026].

::: check chk:swi-which-part
::: figure fig:swi-check-part {fig=b3-10-check-which-part width=1}
Ba tế bào, mỗi tế bào có một bộ phận hỏng. Mỗi tế bào nhận thêm một DNA thứ hai với các bộ phận lành lặn. Với từng tế bào, bạn thấy sản phẩm khi chỉ có DNA thứ nhất, rồi khi có cả hai.
:::

Trong @fig:swi-check-part, mỗi trường hợp được ghi cho operon trên DNA *thứ nhất*.

1. Ở tế bào nào protein ức chế bị hỏng, và ở tế bào nào chỗ của nó bị hỏng?
2. Protein ức chế của tế bào C giữ được DNA nhưng đã mất cái túi cho đường. Vì sao DNA thứ hai không chữa được nó?
3. Một người bạn nói: "Operon nhận ra đường." Bạn sẽ nêu tên bộ phận nào thay vào đó?
:::
