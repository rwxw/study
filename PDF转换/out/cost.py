pages = 58
chars = 54729  # whitespace-stripped body text, PDF 107-163
cpc = chars / 57

def vision(dpi):
    w = 486.24 / 72 * dpi
    h = 703.2 / 72 * dpi
    return (int(w) // 28 + 1) * (int(h) // 28 + 1)

print('avg chars/page', round(cpc))
for dpi in (150, 200, 250, 300):
    print('dpi', dpi, 'vision tok/page', vision(dpi), 'total img tok', vision(dpi) * pages)

txt_tok = chars * 0.65
print('text tokens', round(txt_tok))

for dpi, batch in ((150, 6), (200, 6)):
    v = vision(dpi) * batch
    t = cpc * batch * 0.65
    instr = 1500
    diff_out = cpc * batch * 0.65 * 0.18
    per = v + t + instr
    print(f'-- dpi {dpi} batch {batch}: img {round(v)} txt {round(t)} instr {instr} => input/batch {round(per)}, out {round(diff_out)}')
    nb = -(-pages // batch)
    print(f'   batches {nb}, total in {round(per*nb)}, out {round(diff_out*nb)}, sum {round((per+diff_out)*nb)}')

# naive single long conversation
def naive(dpi, out_full=False):
    total = 0
    acc = 0
    for i in range(pages):
        ctx = acc
        total += ctx + vision(dpi) + cpc * 0.65 + 800
        acc += vision(dpi) + cpc * 0.65 + 400
    return total
print('naive 150dpi serial conv', round(naive(150)))
print('naive 200dpi serial conv', round(naive(200)))
