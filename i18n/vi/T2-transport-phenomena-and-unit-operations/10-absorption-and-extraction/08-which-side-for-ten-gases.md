---
title: Bên nào, với mười chất khí?
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/08-which-side-for-ten-gases.md
source_hash: a9e8219a
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người đem đến cho bạn mười chất khí và một cái tháp có vòng. Với chất nào thì bạn chia nhỏ nước, và với chất nào thì bạn làm khí xoáy lên? Chỉ một cột của một cái bảng là đủ để trả lời.

::: lab lab:abx-which-gas (Mười chất khí, hai lớp màng) {kind=data data=E2/henry-constants}

Chưa có người nào làm thử bài này. Các con số lấy từ một bộ sưu tập lớn, để mở, về các hằng số Henry [@sander2023], và chúng tôi đã chọn mười chất khí trong đó.

**Các con số.** Cột thứ hai là $H$, số mol trong một mét khối nước ở 25 °C cho mỗi pascal của chất khí ở phía trên. Cột thứ ba, $B$, cho biết nó thay đổi thế nào theo nhiệt độ $T$ tính bằng kelvin:
$$ H(T) = H(\qty{298.15}{}\ \mathrm{K})\;\exp\!\left[B\left(\frac{1}{T} - \frac{1}{\qty{298.15}{}\ \mathrm{K}}\right)\right] . $$

| Chất | $H$, mol/(m³ Pa) | $B$, K |
| --- | ---: | ---: |
| helium | 0,0000039 | 15 |
| nitơ | 0,0000064 | 1300 |
| oxygen | 0,000013 | 1500 |
| methane | 0,000014 | 1600 |
| carbon dioxide | 0,00034 | 2300 |
| sulfur dioxide | 0,013 | 2900 |
| propanone | 0,27 | 5500 |
| ammonia | 0,59 | 4200 |
| ethanol | 1,9 | 6400 |
| ethanoic acid | 40 | 6200 |

Các hằng số chỉ tính những phân tử đã tan, không tính các ion mà vài chất trong đó tạo ra trong nước. Hãy coi chữ số thứ hai của mỗi số là một lời đoán.

Lấy $k_\mathrm{g}$ = 0,02 m/s và $k_\mathrm{w}$ = 1,0 × 10⁻⁴ m/s cho cả mười chất, như trong @ex:abx-side.

1. Tỉ số hoà tan là $s = HRT$, với $R$ = 8,314 J/(mol K). Hãy tính nó cho mười chất ở 25 °C.
2. Tính hai trở lực và phần của màng nước. Xếp mười chất thành nhóm: nước quyết định, khí quyết định, cả hai đều đáng kể. Hãy nói bạn đặt ranh giới ở đâu.
3. Với chất nào thì hai màng cân nhau nhất? Tính $k_\mathrm{o}$ cho chất ấy.
4. Bây giờ cho nước ở 5 °C. Tính lại $s$ cho carbon dioxide, propanone và ammonia. Có chất nào đổi nhóm không?
5. Bạn của bạn nói: "Nước lạnh giúp được mọi chất khí." Hãy nhìn cột $B$. Với chất nào trong mười chất thì điều này hầu như không đúng?
6. Màng thật thì khác nhau theo từng chất khí, còn hai hệ số của chúng ta thì không. $k_\mathrm{g}/k_\mathrm{w}$ phải thay đổi bao nhiêu thì oxygen mới rời nhóm của nó?

:::

## Chúng tôi tìm được gì {#sec:abx-ten-gases-answer}

Hãy che phần này lại cho đến khi bạn có cái bảng của riêng mình.

| Chất | $s$ ở 25 °C | Phần của màng nước, phần trăm |
| --- | ---: | ---: |
| helium | 0,0097 | 100 |
| nitơ | 0,016 | 99,99 |
| oxygen | 0,032 | 99,98 |
| methane | 0,035 | 99,98 |
| carbon dioxide | 0,84 | 99,6 |
| sulfur dioxide | 32 | 86 |
| propanone | 670 | 23 |
| ammonia | 1460 | 12 |
| ethanol | 4700 | 4,1 |
| ethanoic acid | 99 000 | 0,20 |

*Ba nhóm.* Nếu bạn đặt ranh giới ở 90 và 10 phần trăm thì nước quyết định với năm chất, màng khí quyết định với hai chất, và ba chất đứng ở giữa. Tỉ số $s$ trải qua bảy luỹ thừa của mười, còn việc đổi từ bên này sang bên kia xảy ra gọn trong hai luỹ thừa. Vì thế trong phần lớn trường hợp, một giá trị $s$ thô là đủ.

*Chất cân nhau nhất* là propanone, với 23 phần trăm ở nước và $k_\mathrm{o}$ = 0,015 m/s. Sulfur dioxide cũng gần cân như thế, ở phía bên kia.

*Nước lạnh.* Ở 5 °C, $s$ là 1,4 với carbon dioxide, 2350 với propanone và 3760 với ammonia. Phần của màng nước giảm còn 99,3; 7,8 và 5,1 phần trăm. Vậy propanone và ammonia chuyển sang nhóm mà màng khí quyết định. Carbon dioxide thì ở lại. Dù vậy tháp của nó vẫn nhỏ đi, vì $s\,k_\mathrm{w}$ đã tăng 1,6 lần. Chúng tôi để $k_\mathrm{w}$ như cũ. Trong nước thật, cái lạnh làm nó nhỏ đi, và một phần của cái lợi mất đi.

*Helium* hầu như không để ý đến nhiệt độ khi ở gần 25 °C.

*Oxygen* có $s$ = 0,032. Muốn nó có dưới 90 phần trăm ở nước, ranh giới $k_\mathrm{g}/k_\mathrm{w}$ phải giảm từ 200 xuống 0,3. Không tháp nào làm được thế. Nhóm của nó là chắc chắn, dù hai hệ số của chúng tôi chỉ là số tròn.

Các acid như sulfur dioxide và ethanoic acid còn tách ra thành ion, và khi ấy nước giữ nhiều hơn cái bảng nói. Phép rửa bằng một base dùng chính điều này.
