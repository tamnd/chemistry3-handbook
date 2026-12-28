---
title: Cắt ra và điền lại
source: content/B3-molecular-biology-for-chemists/05-damage-and-repair/04-cut-out-and-filled-in.md
source_hash: 6a12267a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn viết sai một chỗ trong lá thư gửi bạn mình. Bạn gạch từ ấy đi, rồi viết lại. Nhưng làm sao một tế bào biết ở đó trước kia là gì? Nó không nhớ văn bản. Nó có một thứ tốt hơn, một bản thứ hai nằm ngay đối diện.

## Cắt, điền, khép {#sec:dmg-cut-fill-close}

Hãy lấy chữ U mà nước làm ra từ C. Đối diện nó vẫn là G, và G nói: chỗ này là của C. Vì vậy chữ sai có thể đi hẳn, và không mất gì cả. Công việc có bốn bước, mỗi bước là một hoặc hai liên kết. Hãy theo dõi chúng trong @fig:dmg-cut-out.

::: figure fig:dmg-cut-out {fig=b3-05-cut-out-and-filled-in width=1}
Bốn bước từ một U đến một C. Chữ đi ra, rồi mạch bị cắt, rồi một đơn vị mới vào còn đường trống thì ra, và cuối cùng mạch được khép lại.
:::

1. **Tách.** Enzyme thứ nhất dùng một phân tử nước để tách chữ sai khỏi đường của nó. Nó làm đứt liên kết từ C1′ đến nitơ. Đó là việc mà nước vẫn tự làm, chỉ khác là lần này ở đúng chỗ.
2. **Cắt.** Enzyme thứ hai cắt mạch ở phía 5′ của đường trống. Nó gắn nước vào một phosphate, và để lại một nhóm OH tự do ở một đầu 3′.
3. **Điền.** Một polymerase đặt chữ đúng lên đầu 3′ này. Nó lấy chữ từ một triphosphate, và G nói cho nó biết phải là chữ nào. Đường trống cùng phosphate của nó bị cắt bỏ.
4. **Khép.** Một ligase nối mối nối lại. Bạn đã biết giá của nó từ Chương 4: trong tế bào của ta là một ATP, bị tách xuống thành AMP.

::: definition def:dmg-base-excision-repair (Sự sửa chữa cắt bỏ base) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự sửa chữa cắt bỏ base** là cách sửa chữa trong đó một base bị tổn thương được cắt khỏi đường của nó, đơn vị trống được lấy ra, và chỗ hở được điền bằng chữ ghép đôi với mạch kia.
:::

Tế bào có một enzyme thứ nhất riêng cho từng chữ bị tổn thương: một cho U, một cho 8-oxoguanine, và những enzyme khác [@wikipediabaseexcision2026]. Các bước còn lại thì giống nhau cho tất cả. Còn những chữ tự rụng thì sao? Chúng không cần enzyme thứ nhất nào. Chúng vào ở bước 2. Đó là lí do mười chữ của ba phút vừa rồi không làm bạn đau.

Hãy để ý điều kiện. Cách này chỉ chạy được khi mạch kia còn nguyên và đúng. Một vết cắt qua cả hai mạch ở cùng một chỗ là trường hợp khó hơn, vì đối diện không còn gì để nói cho biết đang thiếu chữ nào. Chương 14 bắt đầu từ đó.

## Một chữ được tìm ra như thế nào {#sec:dmg-how-found}

Bây giờ đến phần khó. Một U nằm *bên trong* chuỗi xoắn, giữa hai chữ bên cạnh, mép quay về chữ bạn của nó. Một enzyme ở bên ngoài chỉ thấy hai mạch và hai cái rãnh. Làm sao nó nắm được một chữ?

Nó lật chữ ra ngoài. Enzyme dành cho U uốn mạch và ép lên đó, và đơn vị xoay ra cho đến khi base của nó nằm trong một cái túi của enzyme. Nó kéo chữ ra, hay nó chờ? Ở đây có hai nhóm không đồng ý với nhau. Một nhóm làm việc với những chữ phát sáng và thấy rằng enzyme chủ động làm việc đó [@bellamy2007]. Nhóm kia thấy rằng một cặp T và A, hoặc U và A, trước hết tự mở ra do nhiệt. Rồi enzyme bắt lấy chữ vốn đã ở ngoài [@parker2007]. Chúng tôi để ngỏ câu hỏi này.

::: figure fig:dmg-turned-out {fig=b3-05-letter-turned-out width=1}
Chữ nằm trong cái túi của nó, vẽ theo bản ghi 1EMH. Các mạch bên của enzyme giữ cái mép phân biệt U với C. Một cái vòng đứng ở nơi mà T có nhóm methyl. Tên các nguyên tử là tên của U; trong tinh thể, vòng của chữ đứng quay ngược lại. Các con số là khoảng cách tính bằng ångström, đo trong bản ghi [@pdb1emh].
:::

Cái túi hỏi hai câu, và cả hai đều là hoá học. *Bạn có phải là C không?* Một asparagine giữ chữ ở O4 và ở hydrogen của N3. C không có oxygen ở C4 và không có hydrogen trên N3, nên nó không vừa. *Bạn có phải là T không?* Ở C5 của chữ có vòng của một tyrosine, cách 3,2 đến 3,3 Å. Chỗ ấy đủ cho một hydrogen, còn một nhóm methyl thì không. Vì vậy enzyme bỏ qua mọi chữ T của văn bản.

Tinh thể này có một mẹo. Trong nó, chữ không thể bị cắt ra, vì chữ được buộc với đường bằng một nguyên tử carbon chứ không phải bằng nitơ. Vì thế vòng của nó đứng quay ngược lại, và bên cạnh tyrosine là một NH ở nơi mà U có một CH. Cái mép mà enzyme giữ thì có cùng các nhóm như ở U. Vậy bức hình cho thấy khoảnh khắc cuối cùng trước khi cắt, và mọi thứ dừng lại ở đó.

## Một miếng vá lớn hơn {#sec:dmg-bigger-patch}

Với hai T trong một khối, một cái túi như thế không dùng được. Các liên kết từ base đến đường vẫn ổn, và không thể lật riêng base ra. Ở đây có những cỗ máy khác, và chúng không hỏi *chữ nào sai*. Chúng hỏi *chuỗi xoắn có hình dạng sai ở đâu*. Chúng cắt mạch ở cả hai phía của chỗ ấy và lấy ra cả một đoạn, trong tế bào của ta dài khoảng 30 chữ [@kim2022]. Sau đó polymerase và ligase làm những việc chúng vẫn làm.

::: figure fig:dmg-bigger-patch {fig=b3-05-bigger-patch width=1}
Sửa chữa một khối. Mạch bị cắt ở cả hai phía, và một đoạn khoảng 30 chữ đi ra cùng với cái khối. Chỗ hở được điền dọc theo mạch kia.
:::

Miếng vá này đắt. Cho một chữ, tế bào trả một triphosphate, cho ba mươi chữ thì trả ba mươi. Nhưng một bộ dụng cụ dùng được cho nhiều loại tổn thương, vì nó sờ thấy một chỗ móp chứ không đọc một công thức.

## Sửa bằng ánh sáng {#sec:dmg-mended-by-light}

Cách sửa đơn giản nhất không lấy gì ra. Nó mở cái vòng trở lại. Nhiều vi khuẩn, thực vật và động vật có một enzyme đậu lên một khối hai T rồi chờ. Nó giữ một chất màu hấp thụ ánh sáng tím hoặc xanh dương. Một photon đến, chất màu cho cái khối một electron, và vòng bốn carbon bung ra. Hai T lại nằm đó như trước, và electron quay về [@wikipediaphotolyase2026].

::: figure fig:dmg-mended-by-light {fig=b3-05-mended-by-light width=1}
Sửa chữa bằng một electron, vẽ gọn. Chất màu F cho đi một electron sau khi nó đã nhận một photon. Hai liên kết giữa hai vòng mở ra, cái này sau cái kia, và electron trở về chất màu.
:::

Có lạ không? Ánh sáng tử ngoại buộc hai chữ vào nhau, còn ánh sáng xanh dương giúp tách chúng ra. Ở đây không có mâu thuẫn. Photon xanh dương không làm đứt các liên kết của cái vòng. Nó nâng một electron của *chất màu* lên, và electron ấy làm việc.

Chúng ta không có enzyme này. Trong các loài thú, những loài có nhau thai đã mất nó, và chúng ta sửa từng khối bằng cách dài hơn [@wikipediaphotolyase2026].

::: check chk:dmg-which-repair
::: figure fig:dmg-check-which {fig=b3-05-check-which-repair width=1}
Bốn chỗ bị tổn thương, từ a đến d, và ba cách sửa, từ 1 đến 3. Tổn thương b nằm trong da của ta, còn c nằm trong một vi khuẩn đứng dưới ánh sáng.
:::

1. Hãy ghép mỗi chỗ bị tổn thương trong @fig:dmg-check-which với một cách sửa. Có một cách được dùng hai lần.
2. Trong ba cách, những cách nào cần mạch kia làm khuôn, và cách nào không cần?
3. Ở chỗ d, chữ G đứng đối diện tổn thương. Polymerase sẽ đặt vào chữ nào?
:::
