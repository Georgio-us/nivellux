"""English copy for the Nivellux home, enquiry form and detail pages."""

HOME = dict(
    nav=['Services', 'Projects', 'Our process', 'Contact'],
    menu='Open navigation', estimate='Request an estimate',
    hero='Turnkey <br>renovations',
    sub='Full and partial renovations for flats, houses and commercial spaces. Get a quote within 24 hours of our visit. Free site visits and measurements in Valencia city only.',
    works='See our work', services='Renovation services',
    services_intro='Tell us what you want to change. We’ll help you define the work before you commit.',
    feature='Full renovations',
    feature_desc='We coordinate the whole renovation, from strip-out and new services to the final finishes.',
    detail='Explore the service', cases=['Apartment · Ruzafa', 'Townhouse · El Cabanyal', 'Restaurant · Pasqual & Sheila', 'Salon · Misha'],
    projects='Completed projects', process='How we work',
    process_intro='We agree each stage up front so you know what’s happening on site.',
    steps=['Define the brief', 'Prepare an estimate', 'Carry out the work', 'Review the result'],
    step_desc=['We discuss the property, your priorities and the changes you want to make.',
               'We set out the work and the order in which it will be done.',
               'We coordinate the trades and materials on site.',
               'We walk through the finished space with you.'],
    faq='Frequently asked questions', journal='Renovation guides', all_articles='All guides',
    articles=[('What does a renovation cost in Valencia?', '/en/blog/renovation-costs-valencia/'),
              ('Building permits for renovations in Valencia', '/en/blog/renovation-permits-valencia/')],
    privacy='Privacy policy', rights='All rights reserved.', case_action='View project',
)

QUICK = dict(
    quote='Request an estimate', obj='Property', area='Floor area', work='Type of work',
    send='Continue', note='We’ll confirm the details before preparing an estimate.',
    objects=['Apartment', 'House', 'Commercial property'],
    areas=['Up to 50 m²', '50–100 m²', '100–150 m²', '150–200 m²', '200+ m²'],
    works=['Full renovation', 'Strip-out', 'Electrical', 'Plumbing', 'Finishing'],
)
DETAIL = dict(
    service_label='Choose the work you need',
    service_points=['One plan for the whole job', 'A clear scope and estimate', 'Stages agreed in advance'],
    service_cards=[
        ('Individual renovation works', 'Book a specific stage of a renovation, such as strip-out, electrical work, plumbing or finishing.'),
        ('Commercial fit-outs', 'Refurbish your business premises with the layout and technical requirements in mind.'),
        ('Building services', 'Electrical, plumbing, heating and ventilation for homes and commercial spaces.'),
    ],
    process_label='From the initial brief to handover',
    process_results=['A shared brief', 'An agreed scope of work', 'Completed stages', 'A joint final walk-through'],
    estimate_title='What goes into your estimate',
    estimate_intro='We start with the property and the work it needs. This makes it easier to compare options before construction starts.',
    estimate_items=[
        ('01', 'Property', 'The type, floor area and condition of the space.'),
        ('02', 'Scope', 'The work you need, from one trade to a full renovation.'),
        ('03', 'Materials', 'Your preferred finishes and materials that affect the scope.'),
        ('04', 'Sequence', 'The order of work and decisions we need to make together.'),
    ],
    estimate_action='Tell us about your property',
    faq_intro='Answers to common questions before your first conversation with us.',
    faqs=[
        ('How do I get an estimate?', 'Tell us the property type, floor area and work you need. We’ll get in touch to confirm the condition of the space and your plans before we prepare an estimate.'),
        ('Can I book only part of a renovation?', 'Yes. We can discuss individual stages such as strip-out, electrical work, plumbing or finishes.'),
        ('When will I know what is included?', 'Once we have discussed the property and its condition, we set out the scope and stages before work begins.'),
        ('What happens if I change my plans during the renovation?', 'We’ll discuss what changes and how it affects the work, materials and schedule.'),
        ('Do you work on commercial premises?', 'Yes. We discuss how the premises will be used and the scope and technical requirements of the fit-out.'),
        ('Where do I start if I don’t have a design?', 'Tell us what you want to achieve and what you already know about the property. We’ll help you work out the next step.'),
    ],
    contact_eyebrow='PLANNING A RENOVATION?', contact_title='Let’s talk about your project.',
    contact_intro='Tell us about your apartment, house or commercial space. We’ll agree what we need to prepare an estimate.',
    contact_quote='Request an estimate', contact_call='Call us', contact_email='Email us',
    footer_desc='Home renovations and commercial fit-outs across Spain.',
    footer_nav='Explore', footer_contacts='Contact', footer_lang='Language',
)

UI = {
    'modal_title': 'Request an estimate', 'modal_desc': 'Tell us about the property and the work you have in mind.',
    'modal_type': 'Property type', 'modal_type_1': 'Apartment', 'modal_type_2': 'House', 'modal_type_3': 'Commercial property',
    'modal_area': 'Floor area (m²)', 'modal_works': 'Work required', 'modal_work_1': 'Strip-out and demolition',
    'modal_work_2': 'Electrical work', 'modal_work_3': 'Plumbing', 'modal_work_4': 'Plastering and finishes',
    'modal_work_5': 'Full renovation', 'modal_contacts': 'Contact details', 'modal_name_ph': 'Full name',
    'modal_btn': 'Send my request', 'modal_success_title': 'Thanks for your enquiry',
    'modal_success_desc': 'We’ve received your request. We’ll be in touch to discuss your renovation.',
    'btn_close': 'Close', 'portf_mod_gallery_title': 'Project photos',
}

DETAIL_TEXT = {
    **UI,
    'portf_mod_stat1_label': 'Project duration', 'portf_mod_stat2_label': 'Property type',
    'portf_mod_steps_title': 'How the work was done', 'portf_mod_tech_title': 'Materials and systems',
    'tech_plaster': 'Machine-applied plaster', 'tech_screed': 'Laser-levelled screed', 'tech_networks': 'New building services',
    'tech_sound': 'Sound insulation', 'tech_paint': 'Final paint finishes', 'tech_facade': 'Façade restoration',
    'tech_smarthome': 'Smart home controls', 'tech_heating': 'Underfloor heating', 'tech_sound_danosa': 'Danosa sound insulation',
    'tech_porcelanosa': 'Porcelanosa porcelain tiles', 'tech_3phase': 'Three-phase electricity', 'tech_vent': 'Commercial extraction',
    'tech_ac': 'Ducted air conditioning', 'tech_micro': 'Microcement', 'tech_fire': 'Fire-resistant materials',
    'tech_hidden': 'Concealed fittings', 'tech_shadow': 'Shadow-gap trim', 'tech_plumbing': 'Multiple plumbing points',
    'tech_light': 'Professional lighting', 'tech_paint_wash': 'Washable paint', 'tech_mold': 'Damp and mould treatment',
    'tech_aero': 'Air-source heat pump', 'tech_eco': 'Energy efficiency',
}

SERVICE_TEXT = {
    'comp': ('Full home renovation', 'We coordinate the full renovation, from the first plans to the final finishes and handover.', [
        ('Strip-out and building work', 'Remove existing finishes and partitions where needed, clear debris and build the new layout.'),
        ('Electrical, plumbing and climate systems', 'Install wiring, water and drainage lines, and air conditioning as specified.'),
        ('Preparation', 'Level walls and floors, apply plaster and install plasterboard where required.'),
        ('Finishes', 'Fit tiles, flooring and skirting and complete the painting.'),
        ('Handover', 'Fit sockets, lights and sanitaryware, then clean and review the completed space.'),
    ]),
    'comm': ('Commercial fit-outs in Valencia', 'Renovation for restaurants, salons, offices and other business premises. We plan around how your space needs to work.', [
        ('Design and permits', 'Coordinate project documentation and account for accessibility and the proposed activity.'),
        ('Electrical capacity', 'Plan circuits and supply around the equipment your business needs.'),
        ('Ventilation and extraction', 'Plan ventilation and extraction for the intended use of the premises.'),
        ('Acoustics', 'Review sound insulation and acoustic requirements with the project team.'),
        ('Fire safety', 'Consider materials, escape routes and fire protection as part of the design.'),
    ]),
    'eng': ('Electrical, plumbing and building services', 'We plan and install the systems that make a property work, including electricity, water, heating and ventilation.', [
        ('Electrical work', 'Plan distribution boards and lay wiring for sockets, switches and equipment.'),
        ('Water and drainage', 'Install or replace supply pipes, drainage and plumbing connections.'),
        ('Heating and ventilation', 'Discuss options for heat pumps, underfloor heating, ducted air conditioning and ventilation.'),
        ('Data and low-voltage systems', 'Plan cabling for internet access, alarms and other low-voltage equipment.'),
    ]),
}
for key, (title, intro, steps) in SERVICE_TEXT.items():
    DETAIL_TEXT.update({f'modal_{key}_title': title, f'modal_{key}_desc': intro})
    for i, (name, description) in enumerate(steps, 1):
        DETAIL_TEXT[f'modal_{key}_step_{i}'] = name
        DETAIL_TEXT[f'modal_{key}_step_{i}_desc'] = description

CASES = [
    ('Full apartment renovation in Ruzafa', 'Ruzafa, Valencia',
     'We redesigned the layout of an older apartment, retaining the original brickwork, replacing the floor structure and renewing the building services and finishes.', '3½ months', 'Apartment', [
        ('Strip-out', 'Removed partitions and exposed the original brickwork.'),
        ('Building services', 'Installed new electrical wiring, plumbing and air conditioning.'),
        ('Preparation', 'Applied plaster and levelled the floor screed.'),
        ('Finishes', 'Installed flooring, painted the walls and fitted concealed doors.'),
     ]),
    ('Townhouse renovation in El Cabanyal', 'El Cabanyal, Valencia',
     'We refurbished a traditional Valencian townhouse, restored its façade, built an open roof terrace and installed underfloor heating and smart home controls.', '5 months', 'Townhouse', [
        ('Façade and roof', 'Restored the façade and waterproofed the roof.'),
        ('Strip-out and structure', 'Strengthened load-bearing elements as part of the renovation.'),
        ('Building services', 'Installed underfloor heating, an air-source heat pump and smart controls.'),
        ('Finishes', 'Completed the interior finishes and fittings.'),
     ]),
    ('Pasqual & Sheila restaurant fit-out', 'Avinguda de França 14, Valencia',
     'We rebuilt the interior for a restaurant, including a new three-phase supply, commercial extraction and sound insulation.', '7 months', 'Restaurant', [
        ('Design and approvals', 'Prepared the design and acoustic documentation for the fit-out.'),
        ('Strip-out', 'Cleared and prepared the premises for the new layout.'),
        ('Building services', 'Installed the electrical supply, ventilation and acoustic treatment.'),
        ('Finishes', 'Finished the interior with porcelain tiles and microcement.'),
     ]),
    ('Apartment refurbishment in Ciutat Vella', 'Ciutat Vella, Valencia',
     'The interior refurbishment incorporated concealed doors, shadow-gap skirting and integrated linear lighting.', '2 months', 'Apartment', [
        ('Interior design', 'Agreed the drawings and visual proposals.'),
        ('Strip-out', 'Prepared the apartment for the new finishes.'),
        ('Preparation', 'Levelled surfaces for concealed and flush fittings.'),
        ('Finishes and lighting', 'Painted walls and installed linear lighting and furniture.'),
     ]),
    ('Misha beauty salon fit-out', 'Plaça de Vannes 6, Valencia',
     'We planned the layout around the salon’s workstations and installed plumbing for multiple basins and lighting suited to beauty treatments.', '5 months', 'Beauty salon', [
        ('Layout', 'Planned the workstations and circulation.'),
        ('Plumbing', 'Ran supply and drainage lines for multiple basins.'),
        ('Lighting', 'Installed task lighting suited to salon work.'),
        ('Finishes', 'Fitted durable flooring, washable walls and the reception area.'),
     ]),
    ('Full apartment renovation in L’Eixample', 'L’Eixample, Valencia',
     'We refurbished an apartment for a young family, replaced its utilities and added sound insulation and an air-source heat pump.', '3½ months', 'Apartment', [
        ('Strip-out', 'Removed non-load-bearing partitions and cleared the space.'),
        ('Building services', 'Rewired the apartment and prepared for the heat pump.'),
        ('Preparation', 'Installed sound insulation, screed and plaster.'),
        ('Finishes', 'Fitted flooring, painted the walls and completed the interior.'),
     ]),
]
for i, (title, address, description, duration, kind, steps) in enumerate(CASES, 1):
    for suffix, value in zip(('title', 'address', 'desc_text', 'stat1_val', 'stat2_val'),
                             (title, address, description, duration, kind)):
        DETAIL_TEXT[f'proj{i}_{suffix}'] = value
    for step, (name, detail) in enumerate(steps, 1):
        DETAIL_TEXT[f'proj{i}_step{step}'] = name
        DETAIL_TEXT[f'proj{i}_step{step}_d'] = detail
