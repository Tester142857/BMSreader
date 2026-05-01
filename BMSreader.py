import os
import decimal
from decimal import Decimal
import tkinter as tk
from tkinter import filedialog
from fractions import Fraction

root = tk.Tk()
root.withdraw()

def analyse_wav_names(wav_names):
    partition_set = ['_', '-', ' ']
    complement_partition_set = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

    name_comp = []
    wav_names = list(set(wav_names))
    wav_names.sort()

    for name in wav_names:        
        compound_idx = [0]
        compound = []
        counter_prev = len(wav_names)
        string_bp_prev = 0
        bp_blacklist = []
        for string_bp in range(1, len(name) + 1):
            if (string_bp == len(name) or name[string_bp - 1] not in partition_set and (name[string_bp] in partition_set or name[string_bp] in complement_partition_set) and not (name[string_bp - 1] in complement_partition_set and name[string_bp] in complement_partition_set)):
                counter = 0
                for name_string in wav_names:
                    if (len(name_string) < string_bp or (len(name_string) == string_bp and name_string != name)):
                        continue
                    if (name_string == name or name_string.startswith(name[:string_bp]) and (name_string[string_bp - 1] not in partition_set and (name_string[string_bp] in partition_set or name_string[string_bp] in complement_partition_set) and not (name_string[string_bp - 1] in complement_partition_set and name_string[string_bp] in complement_partition_set))):
                        counter += 1
                if (counter == 1):
                    if (string_bp_prev not in compound_idx):
                        compound_idx.append(string_bp_prev)
                    counter_prev = counter
                    break
                elif (counter == len(wav_names)):
                    bp_blacklist.append(string_bp)
                elif (counter != counter_prev):
                    if (string_bp_prev not in compound_idx):
                        compound_idx.append(string_bp_prev)
                    counter_prev = counter
                string_bp_prev = string_bp
        compound_idx.append(len(name))
        for i in compound_idx[1:]:
            if (i != 0 and i not in bp_blacklist):
                compound.append(name[:i])
        name_comp.append(compound)

    sup_cat = name_comp[0][0]
    min_depth = 51571
    name_comp_depth = []
    last_group = []
    for idx in range(0, len(name_comp)):
        comp = name_comp[idx]
        if (comp[0] != sup_cat):
            for item in last_group:
                item.append(max(0, min_depth - 2))
                name_comp_depth.append(item)
            min_depth = 51571
            sup_cat = comp[0]
            last_group = []

        last_group.append(comp)
        if (min_depth == 51571 or min_depth >= len(comp)):
            min_depth = len(comp)
            
    for item in last_group:
        item.append(max(0, min_depth - 2))
        name_comp_depth.append(item)

    return name_comp_depth

def parse_single_bmx(file_dir):
    file_name = file_dir.split('/')[-1]
    print(f'    {file_name}')
    file_parent_dir = file_dir.removesuffix(file_name)
    sourse_file = open(file_dir, "r", encoding='utf-8', errors='replace')
    output_name = file_name[0:file_name.rfind('.')]
    output_file = open(f"{file_parent_dir + output_name}.txt", "w+", encoding='utf-8')
    sourse = sourse_file.readlines()

    final_bar = -1
    formatted_sourse = []

    for i in range(0, len(sourse)):
        line = sourse[len(sourse) - i - 1]
        if (line.count('') > 5 and line[1:6].isdigit()):
            final_bar = int(line[1:4])
            break

    note_ass = {}
    exbpm_ass = {}

    sfx_list = []
    valid_flag = []

    header_info_idx = 0
    expansion_info_idx = -1
    main_info_idx = 0

    note_chart = []
    measurement = {}
    bpms = []
    initial_bpm = ()

    for line_idx, line in enumerate(sourse):
        line = line.removesuffix('\n')
        if (line.startswith('#WAV')):
            sfx = line[7:line.rfind('.')]
            sfx_list.append(sfx)
            note_ass[line[4:6]] = sfx
            valid_flag.append(line[4:6])
        elif (line == '*---------------------- HEADER FIELD'):
            header_info_idx = line_idx
        elif (line == '*---------------------- EXPANSION FIELD'):
            expansion_info_idx = line_idx
        elif (line == '*---------------------- MAIN DATA FIELD'):
            main_info_idx = line_idx
        elif (line.startswith('#BPM') and line[4] == ' '):
            initial_bpm = (('000', Fraction(0, 1), float(Decimal(line[5:]))))
        elif ((line.startswith('#BPM') or line.startswith('#bpm')) and line[6] == ' '):
            flag = line[4:6]
            value = float(Decimal(line[7:]))
            exbpm_ass[flag] = value
        elif ((line.startswith('#EXBPM') or line.startswith('#exbpm')) and line[8] == ' ') :
            flag = line[6:8]
            value = float(Decimal(line[9:]))
            exbpm_ass[flag] = value
        formatted_sourse.append((line_idx, line))

    name_comp_depth = analyse_wav_names(sfx_list)
    sfx_sup_cat_parental = {}
    sfx_sup_cat_list = []
    for name_c_d_term in name_comp_depth:
        sfx_sup_cat = name_c_d_term[name_c_d_term[-1]]
        if (sfx_sup_cat not in sfx_sup_cat_list):
            sfx_sup_cat_list.append(sfx_sup_cat)
        sfx_sup_cat_parental[sfx_sup_cat] = name_c_d_term[0:name_c_d_term[-1] + 1]

    irr_bars = []
    
    holding_flags = []
    for idx_line_pair in formatted_sourse[main_info_idx:]:
        line = idx_line_pair[1]

        if (line.startswith('#')):
            bar = line[1:4]
            channel = line[4:6]
            mapping = line.split(' ')[-1].split(':')[-1]
            length = int((mapping.count('') - 1) / 2)

            if (channel in ['01', '11', '12', '13', '14', '15', '16', '17', '18', '19', '21', '22', '23', '24', '25', '26', '27', '28', '29']):
                for i in range(0, length):
                    flag = mapping[2 * i:2 + 2 * i]
                    if (flag != '00' and flag in valid_flag):
                        note_chart.append((bar, Fraction(i, length), note_ass[flag]))
            elif (channel == '02'):
                measure = float(Decimal(mapping))
                measurement[bar] = measure
                if (4 * measure != int(4 * measure)):
                    irr_bars.append(bar)
            elif (channel == '03'):
                for i in range(0, length):
                    flag = mapping[2 * i:2 + 2 * i]
                    if (flag != '00'):
                        bpms.append((bar, Fraction(i, length), int(flag, 16)))
            elif (channel == '08'):
                for i in range(0, length):
                    flag = mapping[2 * i:2 + 2 * i]
                    if(flag != '00'):
                        bpms.append((bar, Fraction(i, length), exbpm_ass[flag]))
            elif (channel in ['51', '52', '53', '54', '55', '56', '57', '58', '59', '61', '62', '63', '64', '65', '66', '67', '68', '69']):
                for i in range(0, length):
                    flag = mapping[2 * i:2 + 2 * i]
                    if (flag != '00' and flag in valid_flag):
                        if (bar, Fraction(i, length), flag, channel) in holding_flags:
                            holding_flags.remove((bar, Fraction(i, length), flag, channel))
                        else:
                            holding_flags.append((bar, Fraction(i, length), flag, channel))
                            note_chart.append((bar, Fraction(i, length), note_ass[flag]))

            else:
                continue

    note_chart = list(set(note_chart))
    note_chart.sort(key = lambda x: (int(x[0]), x[1], x[2]))
    bpms.sort(key = lambda x: (int(x[0]), x[1]))

    if (len(irr_bars) == 1):
        print(f'        Bar {irr_bars[0]} has irregular measurement!')
    elif (len(irr_bars) > 1):
        irr_bars_numbers = ', '.join(irr_bars)
        print(f'        Bars {irr_bars_numbers} have irregular measurements!')

    output_file.write('\n*--------------------------- MEASUREMENTS\n\n')
    measure_pre = ''
    for i in range(0, int(note_chart[-1][0]) + 1):
        i_str = str(i)
        i_pre_str = str(i - 1)
        while len(i_str) < 3:
            i_str = '0' + i_str
        while len(i_pre_str) < 3:
            i_pre_str = '0' + i_pre_str
        measure_val = measurement.get(i_str, 1) 
        if i_str in irr_bars:
            measure_pre = 'NaN'
            guess = ''
            found = False
            for guesslet in range(3, 193):
                if (abs(guesslet * measure_val - int(guesslet * measure_val)) < 0.000001):
                    guess = f'{int(guesslet * measure_val)}/{guesslet}'
                    output_file.write(f'Bar {i}: {guess}?\n')
                    found = True
                    break
                elif (abs(guesslet * measure_val - int(guesslet * measure_val)) < 0.001):
                    guess = f'{int(guesslet * measure_val)}/{guesslet}'
                    output_file.write(f'Bar {i}: {guess}? ({measure_val}/1)\n')
                    found = True
                    break
            if not found:
                output_file.write(f'Bar {i}: {measure_val}/1\n')
        elif (i == 0 or f'{int(4 * measure_val)}/4' != measure_pre):
            output_file.write(f'Bar {i}: {int(4 * measure_val)}/4\n')
            measure_pre = f'{int(4 * measure_val)}/4'
    output_file.write('\n\n\n')
        

    output_file.write('*--------------------------- BPM INFORMATION\n\n')
    if (len(bpms) == 0):
        bpms.append(initial_bpm)
    if (True):
        p_bar = 'ziyang_'
        p_beat = -51571

        for bpm_event in bpms:
            bar, fract, bpm = bpm_event
            irr = bar in irr_bars
            div = 4 * measurement.get(bar, 1)
            num = fract.numerator
            denom = fract.denominator
            beat = int(fract * div)
            if (irr):
                div = int(div) + 1
                if (bar != p_bar):
                    output_file.write(f'Bar {int(bar)}*:\n')
                output_file.write(f'|   {fract.numerator}/{fract.denominator}: {bpm}\n')
                p_bar = bar
                p_beat = -51571
            else: 
                div = int(div)
                fract_in_beat = Fraction(num * div - beat * denom, denom)
                if (bar != p_bar):
                    output_file.write(f'Bar {int(bar)} ({div}/4):\n')
                if ((beat != p_beat or bar != p_bar)):
                    output_file.write(f'|   Beat {beat}:\n')
                output_file.write(f'|   |   {fract_in_beat.numerator}/{fract_in_beat.denominator}: {bpm}\n')
                p_bar = bar
                p_beat = beat
    output_file.write('\n\n\n')
    
    output_file.write('*--------------------------- RHYTHM MAP\n\n')
    p_parental = []
    for sfx_sup_cat in sfx_sup_cat_list:
        parental = sfx_sup_cat_parental[sfx_sup_cat]
        depth = len(parental)
        p_bar = 'ziyang_'
        p_beat = -51571
        
        for i in range(0, depth):
            if ((len(p_parental) < len(parental) and i > len(p_parental) - 1) or parental[i] != p_parental[i]):
                output_file.write('    ' * i + parental[i] + ':\n')
        
        p_parental = parental

        for note in note_chart:
            if note[2].startswith(sfx_sup_cat):
                bar, fract, sfx = note
                irr = bar in irr_bars
                div = 4 * measurement.get(bar, 1)
                num = fract.numerator
                denom = fract.denominator
                if (irr):
                    if (bar != p_bar):
                        output_file.write('    ' * depth + f'Bar {int(bar)}*:\n')
                    output_file.write('    ' * depth + f'|   {fract.numerator}/{fract.denominator}: {sfx}\n')
                    p_bar = bar
                    p_beat = -173
                else:
                    beat = int(fract * div)
                    div = int(div)
                    fract_in_beat = Fraction(num * div - beat * denom, denom)
                    if (bar != p_bar):
                        output_file.write('    ' * depth + f'Bar {int(bar)} ({div}/4):\n')
                    if (beat != p_beat or bar != p_bar):
                        output_file.write('    ' * depth + f'|   Beat {beat}:\n')
                    output_file.write('    ' * depth + f'|   |   {fract_in_beat.numerator}/{fract_in_beat.denominator}: {sfx}\n')
                    p_bar = bar
                    p_beat = beat
            else:
                continue
        output_file.write('\n')

    if (len(irr_bars) != 0):
        output_file.write('*: This bar has a measure other than ?/4. If intentional, see "Soft Landing in BMS"; if not, it might be because of measurements that aren\'t based on quarter notes, such as 7/8. To avoid ambiguity, the potential measurement would be marked with a question mark beside it. It may be taken as a reference.')

    sourse_file.close()
    output_file.close()
    print(f'        Successfully parsed as {output_name}.txt .')

def main():
    files = []

    files = filedialog.askopenfilenames(title="Select the files you want to convert:", filetypes=[("Chart Files", "*.bme *.bms"), ("All Files", "*.*")])
#    >.<
    print("Selected directory of file(s):")
    for file in files:
        try:
            parse_single_bmx(file)
        except Exception as e:
            print(f'        Exception: {e}.')

if __name__ == '__main__':
    main()
