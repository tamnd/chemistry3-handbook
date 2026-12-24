---
title: Một danh sách công thức
source: content/A2-structure-determination-by-spectroscopy/02-missing-mass/04-a-list-of-formulas.md
source_hash: caf1e585
translator: agent:vi-2026-12
reviewed_by: ""
---

## Con số và tấm lưới {#sec:mas-net}

Từ đầu đến giờ bạn có bốn nghi phạm, và có người đã cho bạn biết tên của họ. Thường thì chẳng ai cho biết cả. Chỉ có một con số và một tờ giấy trắng.

Một ion mang một điện tích đo được ở 166,0623. Nó gồm những nguyên tử nào? Giả sử ta cho phép carbon, hydrogen, nhiều nhất bốn nguyên tử nitơ và nhiều nhất tám nguyên tử oxygen. Khi đó ta viết ra được mọi công thức có số nguyên 166. Có 59 công thức như thế, nếu không tính những công thức có nhiều hydrogen hơn mức một ion chứa nổi. Hầu hết bị loại ngay, vì phần thập phân của chúng ở quá xa. Xa là bao xa? Điều đó tuỳ vào việc bạn tin thiết bị đến đâu.

Hãy nghĩ đến một tấm lưới. Bạn giăng nó trên trục số, tâm lưới đặt ở khối lượng đo được, và *dung sai* cho biết lưới mở rộng bao nhiêu. Công thức nào nằm trong lưới thì còn trong danh sách. Công thức nào nằm ngoài thì bị gạch. Dung sai 5 ppm ở 166 u vươn ra 0,0008 u về mỗi phía.

::: figure fig:mas-net {fig=a2-02-ppm-net width=1 interactive=net-slider}
Ba tấm lưới trên cùng một khối lượng đo được, 166,0623. Mỗi vạch ngắn là một công thức gồm C, H, nhiều nhất bốn N và nhiều nhất tám O. Đây là kết quả tính. Trên màn hình bạn có thể mở lưới rộng ra và xem số công thức thay đổi.
:::

::: example ex:mas-net (Năm, hai mươi, một trăm)
Những công thức nào nằm trong lưới 5 ppm, 20 ppm và 100 ppm quanh 166,0623?

Máy tính cộng mọi tổng có thể có của bốn khối lượng và giữ lại những tổng nằm trong lưới. Kết quả là như sau.

| Lưới | Các công thức trong lưới, mỗi công thức là một ion mang một điện tích |
| --- | --- |
| 5 ppm | $\ce{C9H10O3}$ |
| 20 ppm | công thức trên, và $\ce{C7H8N3O2}$, $\ce{C12H8N}$ |
| 100 ppm | các công thức trên, và $\ce{C4H10N2O5}$, $\ce{C3H10N4O4}$, $\ce{C5H12NO5}$, $\ce{C11H6N2}$, $\ce{C8H10N2O2}$, $\ce{C8H8NO3}$, $\ce{C6H6N4O2}$, $\ce{C5H10O6}$, $\ce{C13H10}$, $\ce{C3H8N3O5}$ |

Một con cá, ba con cá, mười ba con cá. Ion $\ce{C9H10O3^{.+}}$ nặng 166,06245 u, và khối lượng đo được thấp hơn nó 0,9 ppm.

Hãy nhớ ion này. Nó sẽ trở lại trong Chương 14, là hồ sơ đầu tiên của những vụ án tồn đọng.
:::

Bạn kiểm tra được một danh sách như thế mà không cần máy tính. Số nguyên và phần thập phân là hai cuốn sổ riêng. Trong cuốn sổ phần thập phân, mỗi nguyên tử hydrogen thêm 7,8 phần nghìn, mỗi nguyên tử nitơ thêm 3,1, và mỗi nguyên tử oxygen bớt 5,1. Công thức phải có $62{,}3 + 0{,}5 = 62{,}8$ phần nghìn, sau khi trả lại electron. Mười hydrogen và ba oxygen cho $78{,}3 - 15{,}3 = 63{,}0$. Với ba chữ số thập phân thì không thể khớp hơn được nữa. Bây giờ hãy thử chín carbon, mười hydrogen và ba oxygen trong cuốn sổ kia: $108 + 10 + 48 = 166$. Cả hai cuốn sổ đều đúng.

## Làm cho danh sách ngắn lại {#sec:mas-shorten}

Giả sử thiết bị không tốt, và bạn chỉ dám tin đến 100 ppm. Khi đó có mười ba công thức trong danh sách. Đừng bỏ vụ án. Danh sách có những chỗ yếu, và bạn không cần cái cân tốt hơn mới tìm ra chúng.

*Cái sàng thứ nhất là $D$.* Hãy tính số vòng và liên kết đôi của từng công thức bằng @eq:ske-unsaturation. Năm trong mười ba công thức cho một số có nửa: $\ce{C7H8N3O2}$, $\ce{C12H8N}$, $\ce{C5H12NO5}$, $\ce{C8H8NO3}$ và $\ce{C3H8N3O5}$. Nếu bạn có lí do để nghĩ rằng pic ấy là cả phân tử thì năm công thức này bị gạch. Còn lại tám.

*Cái sàng thứ hai là pic nhỏ ở 167.* Cứ khoảng một trăm nguyên tử carbon thì có một nguyên tử ¹³C, nặng hơn một đơn vị. Vì thế mỗi nguyên tử carbon trong công thức thêm khoảng 1,1 phần trăm vào pic cao hơn phân tử một đơn vị. Chương 3 làm thành một phương pháp từ điều này. Giả sử pic ở 167 cao 10 phần trăm, và bạn tin rằng giá trị thật nằm giữa 8,5 và 11,5. Mười phần trăm hợp với chín nguyên tử carbon, và không hợp với ba hay mười ba. @fig:mas-shorten cho thấy những công thức nào lọt sàng.

::: figure fig:mas-shorten {fig=a2-02-shorten-the-list width=1}
Mười ba công thức và hai cái sàng. Cái thứ nhất giữ lại những công thức có $D$ nguyên. Cái thứ hai so pic ở 167, tính cho từng công thức, với 10 phần trăm. Chiều cao này là số tự đặt cho trang này.
:::

Còn lại hai công thức, $\ce{C9H10O3}$ và $\ce{C8H10N2O2}$. Công thức thứ hai cách khối lượng đo được 69 ppm, nên chỉ cần tấm lưới 60 ppm là đã bỏ được nó.

*Cái sàng thứ ba là một nhân chứng khác.* Danh sách carbon đếm số loại nguyên tử carbon, và hồng ngoại tìm những liên kết nhất định. Vài chương nữa bạn sẽ có cả hai.

## Hai con cá trong lưới {#sec:mas-two-fish}

::: example ex:mas-two-in-the-net (Khi lưới đã hẹp hết mức)
Một ion đo được ở 222,0892. Con số này là số tự đặt cho trang này. Thiết bị tốt, và lưới có 5 ppm. Vẫn cho phép những nguyên tử như trước. Bạn ghi gì vào hồ sơ?

Lưới vươn ra 0,0011 u về mỗi phía. Trong đó có hai công thức.

| Ion | Khối lượng chính xác, u | $\Delta$, ppm | $D$ | Pic ở 223, phần trăm |
| --- | --- | --- | --- | --- |
| $\ce{C12H14O4^{.+}}$ | 222,0887 | +2,4 | 6 | 13,3 |
| $\ce{C13H10N4^{.+}}$ | 222,0900 | −3,6 | 11 | 15,6 |

Ta dễ muốn chọn ngay công thức đầu, vì 2,4 nhỏ hơn 3,6. Nhưng dung sai nói rằng thiết bị có thể sai đến 5 ppm. Trong giới hạn ấy, sai số nhỏ không phải là manh mối tốt hơn sai số lớn. $D$ nguyên cũng không giúp gì, còn pic ở 223 thì khác nhau quá ít.

Vậy hãy ghi: "Còn hai công thức trong danh sách." Đó là một câu trả lời đầy đủ. Manh mối tiếp theo phải là điều mà hai công thức trả lời khác nhau. Danh sách carbon làm được việc này, hoặc một phép đo với lưới 1 ppm.
:::

Một chương trình cho bạn danh sách trong một phần mười giây, với con số đẹp nhất nằm trên cùng. Điều đó giúp rất nhiều, nhưng nó không phải là kết luận. Chương trình chỉ biết những nguyên tố mà bạn đã cho phép. Nếu trong phân tử có một nguyên tử fluorine mà không ai nghĩ đến fluorine, danh sách sẽ dài, ngăn nắp và sai.

::: figure fig:mas-check-net {fig=a2-02-check-net width=1}
Cho câu hỏi bên dưới. Hai khối lượng đo được, tự đặt cho trang này, mỗi khối lượng có một tấm lưới. Các vạch ngắn là những ion và khối lượng chính xác của chúng.
:::

::: check chk:mas-net
Tấm lưới thứ nhất đặt ở 28,0064 và có 40 ppm. Tấm thứ hai đặt ở 43,0400 và có 300 ppm.

1. Những ion nào nằm trong tấm lưới thứ nhất, và những ion nào trong tấm thứ hai?
2. Tính $D$ cho các ion trong tấm lưới thứ hai. Ion nào có thể là cả một phân tử?
3. Bạn khép tấm lưới thứ hai lại đến đâu thì trong đó chỉ còn một ion?
4. Có người khép tấm lưới thứ hai lại còn 20 ppm. Bây giờ trong đó có gì, và bạn kết luận thế nào?
:::

## Vì sao nặng thì khó {#sec:mas-heavy}

Có lẽ bây giờ bạn có cảm giác rằng bốn chữ số thập phân lúc nào cũng đủ. Với phân tử nhỏ thì đủ. Ở 44 u chỉ có vài công thức. Ở 166 u có 33 công thức với $D$ nguyên, và ở 500 u có 144, với cùng giới hạn cho nitơ và oxygen. Tất cả phải chia nhau cùng một khoảng thập phân nhỏ, nên chúng đứng ngày càng sát nhau. Mà tấm lưới cũng rộng ra, vì 5 ppm của một khối lượng lớn thì nhiều hơn 5 ppm của một khối lượng nhỏ. Cá nhiều hơn, và lưới mở rộng hơn. @exr:mas-net-at-500 cho bạn ước lượng xem mọi chuyện khó đến mức nào.
