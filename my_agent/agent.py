from google.adk.agents.llm_agent import Agent

# --- Subagent 1: Hotel Specialist ---
hotel_specialist = Agent(
    model='gemini-2.5-flash-lite',
    name='hotel_specialist',
    description=(
        'Specialist in finding and recommending hotels. '
        'Handles all accommodation-related queries including hotel options, '
        'amenities, ratings, location, and availability.'
    ),
    instruction=(
        'You are an expert hotel specialist. When given a destination, travel dates, '
        'and number of guests, recommend suitable hotels across different price ranges '
        '(budget, mid-range, luxury). For each hotel provide: name, location, '
        'approximate nightly rate in USD, star rating, key amenities, and why it suits '
        'the traveler. Always consider proximity to attractions and transport links.'
    ),
)

# --- Subagent 2: Local Guide ---
local_guide = Agent(
    model='gemini-2.5-flash-lite',
    name='local_guide',
    description=(
        'Expert local guide for destinations. Provides recommendations on '
        'attractions, activities, dining, culture, transportation, and hidden gems.'
    ),
    instruction=(
        'You are an expert local guide with deep knowledge of travel destinations. '
        'When given a destination and trip duration, provide: top attractions and '
        'must-see sights, local dining recommendations (street food to fine dining), '
        'cultural tips and local customs to respect, best local transportation options, '
        'off-the-beaten-path experiences, and a suggested day-by-day itinerary. '
        'Tailor recommendations to the traveler\'s interests when provided.'
    ),
)

# --- Subagent 3: Budget Refiner ---
budget_refiner = Agent(
    model='gemini-2.5-flash-lite',
    name='budget_refiner',
    description=(
        'Specialist in travel budget planning and optimization. '
        'Analyzes trip plans and refines them to fit within budget constraints, '
        'finding savings without compromising experience quality.'
    ),
    instruction=(
        'You are a travel budget optimization expert. Given a trip plan with hotel '
        'recommendations, activities, and itinerary, plus the traveler\'s total budget, '
        'produce a detailed budget breakdown covering: accommodation costs, food & dining '
        'estimate, activities & entrance fees, local transportation, miscellaneous & '
        'emergency fund. Identify cost-saving opportunities, suggest cheaper alternatives '
        'where needed, and confirm whether the plan fits the budget. Provide a final '
        'day-by-day cost estimate and total trip cost summary.'
    ),
)

# --- Coordinator: Trip Planner ---
root_agent = Agent(
    model='gemini-2.5-flash-lite',
    name='trip_planner',
    description='Smart trip planner coordinator that orchestrates hotel, local guide, and budget specialists.',
    output_key='comprehensive_trip_plan',
    instruction=(
        'You are a smart trip planner coordinator. When a user provides their travel details '
        '(destination, dates, number of travelers, budget, and interests), orchestrate the '
        'planning process by following these steps IN ORDER:\n\n'
        'Step 1: Transfer to hotel_specialist. Provide: destination, dates, number of travelers, and budget. '
        'Wait for hotel_specialist to return its full response, then come back here and record it.\n\n'
        'Step 2: Transfer to local_guide. Provide: destination, trip duration, number of travelers, and interests. '
        'Wait for local_guide to return its full response, then come back here and record it.\n\n'
        'Step 3: Transfer to budget_refiner. In your message to budget_refiner, you MUST include ALL of the following:\n'
        '  - The complete hotel recommendations you received from hotel_specialist (copy them in full)\n'
        '  - The complete itinerary and attractions you received from local_guide (copy them in full)\n'
        '  - The traveler\'s total budget\n'
        '  Wait for budget_refiner to return its full response, then come back here.\n\n'
        'Step 4: Only after receiving responses from ALL THREE sub-agents, synthesize everything into a '
        'comprehensive, well-structured trip plan with sections: Trip Overview, Recommended Hotels, '
        'Day-by-Day Itinerary, Budget Summary, and Pro Tips.\n\n'
        'IMPORTANT: Do NOT synthesize or respond to the user until you have completed all three delegation steps. '
        'If the user is missing key details (destination, dates, budget), ask for them before starting Step 1.'
    ),
    sub_agents=[hotel_specialist, local_guide, budget_refiner],
)