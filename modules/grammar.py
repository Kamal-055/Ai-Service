"""
Smart Grammar Detection using Dependency Parsing
Eliminates false positives by using linguistic structure analysis
"""

import spacy
from typing import List, Dict, Tuple


class SmartGrammarDetector:
    """
    Linguistically accurate grammar detection using spaCy dependency parsing
    Eliminates false positives from naive rule-based approaches
    """
    
    def __init__(self, nlp=None):
        """Initialize with spaCy model"""
        self.nlp = nlp or spacy.load("en_core_web_sm")
        
        # Abstract noun patterns (should NOT require articles)
        self.abstract_nouns = {
            'peace', 'love', 'freedom', 'justice', 'equality', 'darkness', 'light',
            'education', 'knowledge', 'wisdom', 'courage', 'truth', 'beauty',
            'happiness', 'sadness', 'anger', 'fear', 'hope', 'faith', 'trust',
            'progress', 'change', 'power', 'strength', 'unity', 'diversity',
            'innovation', 'creativity', 'leadership', 'democracy', 'liberty',
            'development', 'growth', 'experience', 'success', 'failure', 'life',
            'death', 'birth', 'health', 'wealth', 'poverty', 'opportunity',
            'technology', 'society', 'culture', 'tradition', 'heritage', 'history',
            'future', 'sustainability', 'responsibility', 'awareness', 'consciousness'
        }
        
        # Mass nouns (uncountable - should NOT require articles)
        self.mass_nouns = {
            'water', 'air', 'music', 'advice', 'information', 'furniture',
            'equipment', 'luggage', 'software', 'hardware', 'research',
            'evidence', 'money', 'time', 'space', 'energy', 'work',
            'traffic', 'weather', 'news', 'homework', 'housework', 'poetry',
            'literature', 'art', 'chaos', 'progress', 'employment', 'jewelry'
        }
        
        # Comprehensive uncountable noun set (expanded for better coverage)
        self.uncountable_nouns = {
            'education', 'information', 'progress', 'action', 'inaction',
            'hesitation', 'responsibility', 'determination', 'awareness',
            'justice', 'freedom', 'advice', 'equipment', 'knowledge',
            'research', 'development', 'growth', 'change', 'effort',
            'support', 'help', 'guidance', 'assistance', 'cooperation',
            'collaboration', 'courage', 'determination', 'patience',
            'perseverance', 'resilience', 'compassion', 'empathy',
            'understanding', 'wisdom', 'intelligence', 'creativity',
            'innovation', 'leadership', 'management', 'communication',
            'feedback', 'criticism', 'praise', 'recognition', 'respect',
            'honor', 'dignity', 'integrity', 'honesty', 'transparency',
            'accountability', 'sustainability', 'diversity', 'equality',
            'unity', 'peace', 'harmony', 'stability', 'security',
            'safety', 'protection', 'privacy', 'infrastructure',
            'technology', 'machinery', 'equipment', 'furniture',
            'luggage', 'baggage', 'cargo', 'traffic', 'transportation',
            'evidence', 'proof', 'data', 'content', 'material',
            'software', 'hardware', 'appliance', 'machinery',
            'music', 'art', 'poetry', 'literature', 'entertainment',
            'weather', 'climate', 'sunshine', 'rain', 'snow',
            'thunder', 'lightning', 'darkness', 'light', 'brightness'
        }
        
        # Fixed expressions that don't need articles
        self.fixed_expressions = {
            'home to', 'backbone of', 'heart of', 'soul of', 'spirit of',
            'essence of', 'symbol of', 'sign of', 'example of', 'result of',
            'means of', 'source of', 'center of', 'focus of', 'product of'
        }
    
    def analyze_grammar(self, text: str, rhetorical_context: Dict = None) -> Dict:
        """
        Analyze grammar using dependency parsing - includes structural error detection
        
        Args:
            text: Text to analyze
            rhetorical_context: Optional dict with rhetorical device info for context-aware analysis
        
        Returns:
            Dict with real grammar errors and structural errors
        """
        doc = self.nlp(text)
        
        minor_errors = []
        structural_errors = []
        verb_errors = []  # Medium severity - verb construction errors
        
        # Check structural sentence integrity (fragments, missing verbs, etc.)
        structure_errors = self._check_sentence_structure(doc, rhetorical_context)
        structural_errors.extend(structure_errors)
        
        # Check verb constructions (auxiliary + verb forms)
        verb_construction_errors = self._check_verb_constructions(doc)
        verb_errors.extend(verb_construction_errors)
        
        # Check subject-verb agreement (minor error)
        agreement_errors = self._check_subject_verb_agreement(doc)
        minor_errors.extend(agreement_errors)
        
        # Check article usage (minor error)
        article_errors = self._check_articles_contextual(doc)
        minor_errors.extend(article_errors)
        
        # Check preposition errors (minor error)
        prep_errors = self._check_prepositions(doc)
        minor_errors.extend(prep_errors)
        
        # Check pronoun-antecedent agreement (minor error)
        pronoun_errors = self._check_pronoun_agreement(doc)
        minor_errors.extend(pronoun_errors)
        
        # Combine all errors
        all_errors = minor_errors + verb_errors + structural_errors
        
        # Calculate grammar score with NONLINEAR PENALTY (stronger penalty for errors)
        total_words = len([token for token in doc if not token.is_punct])
        
        if total_words == 0:
            grammar_score = 0
        else:
            # Calculate error rate (errors per word)
            total_errors = len(minor_errors) + len(verb_errors) + len(structural_errors)
            error_rate = total_errors / total_words
            
            # NONLINEAR PENALTY FORMULA: More errors = exponentially worse score
            # error_rate < 0.02 (2%): Minor penalty
            # 0.02 <= error_rate < 0.05 (2-5%): Moderate penalty
            # error_rate >= 0.05 (5%+): Strong penalty multiplier
            
            if error_rate < 0.02:
                # Minimal errors: 95-100 range
                grammar_score = max(95, 100 - (error_rate * 250))
            elif error_rate < 0.05:
                # Moderate errors: 70-95 range
                grammar_score = max(70, 100 - (error_rate * 400))
            else:
                # High error rate: Strong exponential penalty
                grammar_score = max(0, 100 - (error_rate * 600))
            
            grammar_score = round(float(grammar_score), 1)
        
        return {
            "grammar_score": grammar_score,
            "real_grammar_errors": all_errors,
            "error_count": len(all_errors),
            "minor_errors": len(minor_errors),
            "verb_construction_errors": len(verb_errors),
            "structural_errors": len(structural_errors),
            "error_rate": len(all_errors) / max(total_words, 1)
        }
    
    def _check_sentence_structure(self, doc, rhetorical_context: Dict = None) -> List[Dict]:
        """
        Check for structural sentence errors:
        - Sentence fragments (missing verb or subject)
        - Incomplete clauses
        - Broken dependency trees
        - Random phrase chaining
        
        Differentiates between broken grammar and intentional rhetorical fragments.
        """
        errors = []
        
        # Check if rhetorical devices are present
        has_rhetorical_devices = False
        if rhetorical_context:
            devices = rhetorical_context.get('rhetorical_devices', {})
            has_rhetorical_devices = any([
                devices.get('anaphora'),
                devices.get('epistrophe'),
                devices.get('parallelism'),
                devices.get('repetition')
            ])
        
        sentences = list(doc.sents)
        
        for idx, sent in enumerate(sentences):
            sent_text = sent.text.strip()
            tokens = [t for t in sent if not t.is_punct and not t.is_space]
            
            # Skip very short sentences if they're rhetorical/stylistic
            if len(tokens) < 2:
                continue
            
            # 1. Check for ROOT verb presence
            has_root_verb = False
            root_token = None
            for token in sent:
                if token.dep_ == "ROOT":
                    root_token = token
                    if token.pos_ in ["VERB", "AUX"]:
                        has_root_verb = True
                    break
            
            # REFINEMENT: Short rhetorical fragment rule
            # If sentence <= 6 tokens with clear structure AND rhetorical context, likely rhetorical
            is_short_rhetorical = False
            if len(tokens) <= 6 and has_rhetorical_devices:
                has_noun_phrase = any(token.pos_ in ["NOUN", "PROPN"] for token in sent)
                has_verb_phrase = any(token.pos_ in ["VERB", "AUX"] for token in sent)
                # Only allow if has some grammatical structure
                if has_noun_phrase or has_verb_phrase:
                    is_short_rhetorical = True
            
            if not has_root_verb and len(tokens) >= 4 and not is_short_rhetorical:
                # Check for valid rhetorical patterns even without ROOT verb
                is_valid_rhetorical_pattern = False
                
                # Pattern 1: Infinitive constructions ("Time to change", "Time to fix what is broken")
                has_infinitive = any(token.tag_ == "TO" and token.head.pos_ == "VERB" for token in sent)
                if has_infinitive and len(tokens) <= 8:
                    is_valid_rhetorical_pattern = True
                
                if not is_valid_rhetorical_pattern:
                    # True fragment: no main verb and not a valid rhetorical pattern
                    errors.append({
                        "type": "sentence_fragment",
                        "context": sent_text,
                        "suggestion": "This sentence lacks a main verb. Add a verb to complete the thought.",
                        "severity": "high"
                    })
                continue  # Skip further checks for this fragment
            
            # 2. Check for subject presence (if verb exists)
            if has_root_verb and root_token:
                has_subject = any(
                    child.dep_ in ["nsubj", "nsubjpass", "csubj", "csubjpass", "expl"]
                    for child in root_token.children
                )
                
                # REFINEMENT: Enhanced imperative detection
                is_imperative = False
                
                # Check if first token is a verb (imperative form)
                first_token = tokens[0] if tokens else None
                if first_token and first_token.pos_ == "VERB" and first_token.tag_ == "VB":
                    is_imperative = True
                
                # Check for "let us/me" pattern anywhere in first 3 tokens
                for i in range(min(3, len(tokens) - 1)):
                    if tokens[i].text.lower() == "let" and tokens[i + 1].text.lower() in ["us", "me"]:
                        is_imperative = True
                        break
                
                # Check for common imperative verbs
                if root_token and root_token.tag_ in ["VB", "VBP"]:
                    # Get the actual first verb in the sentence
                    first_verb = None
                    for token in tokens:
                        if token.pos_ == "VERB":
                            first_verb = token.text.lower()
                            break
                    
                    if first_verb in [
                        "go", "come", "do", "make", "take", "give", "bring", "tell", "know", 
                        "think", "see", "look", "let", "help", "stop", "try", "keep", "start", 
                        "begin", "remember", "consider", "imagine", "listen", "watch", "wait"
                    ]:
                        is_imperative = True
                
                if not has_subject and not is_imperative and len(tokens) >= 4 and not is_short_rhetorical:
                    errors.append({
                        "type": "missing_subject",
                        "context": sent_text,
                        "suggestion": "This sentence is missing a clear subject. Who or what is performing the action?",
                        "severity": "high"
                    })
            
            # 3. REFINEMENT: Check clause completeness with rhetorical flexibility
            subordinate_markers = ["because", "although", "though", "since", "while", "whereas", "if", "unless", "until", "when", "whenever", "where"]
            first_word = sent_text.split()[0].lower() if sent_text else ""
            
            if first_word in subordinate_markers:
                # Check if this is rhetorical continuation or emphasis
                is_rhetorical_continuation = False
                
                # Allow short subordinate clauses as rhetorical emphasis
                # Examples: "Because change is not automatic." "When times are tough."
                if len(tokens) <= 7:
                    is_rhetorical_continuation = True
                
                # If previous sentence exists, definitely allow as continuation
                if idx > 0:
                    is_rhetorical_continuation = True
                
                if not is_rhetorical_continuation:
                    # This starts with subordinating conjunction - check if incomplete
                    has_main_clause = False
                    for token in sent:
                        # Look for independent verb that's not part of subordinate clause
                        if token.dep_ == "ROOT" and token.pos_ in ["VERB", "AUX"]:
                            # Check if there's content after subordinate clause
                            subordinate_children = [c for c in token.children if c.dep_ == "advcl"]
                            if subordinate_children:
                                has_main_clause = True
                    
                    # Only penalize if clearly incomplete and not rhetorical
                    if len(tokens) < 8 and not has_main_clause:
                        errors.append({
                            "type": "incomplete_clause",
                            "context": sent_text,
                            "suggestion": f"This subordinate clause starting with '{first_word}' needs a main clause to be complete.",
                            "severity": "high"
                        })
            
            # 4. Check for dependency tree sanity (overloaded coordination)
            cc_count = sum(1 for token in sent if token.dep_ == "cc")  # Coordinating conjunctions
            conj_count = sum(1 for token in sent if token.dep_ == "conj")  # Conjuncts
            
            # Too many coordinating conjunctions relative to sentence length = likely broken
            if cc_count >= 3 and len(tokens) < 15:
                errors.append({
                    "type": "overloaded_coordination",
                    "context": sent_text,
                    "suggestion": "This sentence has too many coordinating conjunctions (and, or, but). Consider breaking it into multiple sentences.",
                    "severity": "medium"
                })
            
            # 5. Check for random phrase chaining (multiple commas without proper structure)
            comma_count = sum(1 for token in sent if token.text == ",")
            if comma_count >= 3 and len(tokens) < 12:
                # Check if it's actually a list (which is fine)
                is_list = conj_count >= 2
                if not is_list:
                    errors.append({
                        "type": "random_phrase_chaining",
                        "context": sent_text,
                        "suggestion": "This sentence chains multiple phrases with commas without clear structure. Revise for clarity.",
                        "severity": "high"
                    })
            
            # 6. REFINEMENT: Check for incomplete predicate with rhetorical awareness
            if len(tokens) >= 3 and len(tokens) <= 5 and not is_short_rhetorical:
                # Check if it has meaningful structure
                has_verb = any(token.pos_ in ["VERB", "AUX"] for token in sent)
                has_noun = any(token.pos_ in ["NOUN", "PROPN", "PRON"] for token in sent)
                
                # Special check for broken gerund constructions
                has_gerund = any(token.tag_ == "VBG" for token in sent)
                has_incomplete_structure = False
                
                if has_gerund:
                    # Check if it's a proper gerund phrase or broken
                    # "knowing to charity" is broken (gerund + preposition + noun without proper structure)
                    prep_after_gerund = False
                    for i, token in enumerate(tokens):
                        if token.tag_ == "VBG" and i < len(tokens) - 1:
                            next_token = tokens[i + 1]
                            if next_token.pos_ == "ADP":  # Preposition after gerund
                                prep_after_gerund = True
                                break
                    
                    # Gerund + preposition without auxiliary or proper clause structure is incomplete
                    if prep_after_gerund:
                        has_incomplete_structure = True
                
                # If it has nouns but no finite verb, and it's not a title/heading style
                if (has_noun and not has_verb) or has_incomplete_structure:
                    # Check if it's question words or rhetorical
                    rhetorical_starters = ["what", "why", "how", "who", "where", "when", "which", "time"]
                    starts_with_rhetorical = sent_text.split()[0].lower() in rhetorical_starters
                    
                    # Don't penalize if rhetorical devices present and short
                    if not starts_with_rhetorical and not has_rhetorical_devices:
                        errors.append({
                            "type": "incomplete_predicate",
                            "context": sent_text,
                            "suggestion": "This phrase lacks a complete predicate. Add a verb and complete the thought.",
                            "severity": "high"
                        })
        
        return errors
    
    def _check_subject_verb_agreement(self, doc) -> List[Dict]:
        """
        Check subject-verb agreement using dependency parsing
        """
        errors = []
        
        for token in doc:
            if token.pos_ == "VERB" and token.dep_ == "ROOT":
                # Find the subject
                subjects = [child for child in token.children if child.dep_ in ["nsubj", "nsubjpass"]]
                
                for subj in subjects:
                    # Check number agreement
                    # Singular subject needs singular verb (except "I" and "you")
                    if subj.tag_ in ["NN", "NNP"] and token.tag_ in ["VBP"]:  # Plural verb with singular subject
                        if subj.text.lower() not in ["i", "you"]:
                            errors.append({
                                "type": "subject_verb_agreement",
                                "subject": subj.text,
                                "verb": token.text,
                                "suggestion": f"'{subj.text}' is singular and requires a singular verb form",
                                "severity": "high"
                            })
                    
                    # Plural subject needs plural verb
                    elif subj.tag_ in ["NNS", "NNPS"] and token.tag_ in ["VBZ"]:  # Singular verb with plural subject
                        errors.append({
                            "type": "subject_verb_agreement",
                            "subject": subj.text,
                            "verb": token.text,
                            "suggestion": f"'{subj.text}' is plural and requires a plural verb form",
                            "severity": "high"
                        })
        
        return errors
    
    def _check_verb_constructions(self, doc) -> List[Dict]:
        """
        Check verb construction patterns and auxiliary + verb form correctness
        Detects errors like:
        - "I am talk" (should be "talking")
        - "will controlling" (should be "control")
        - "does not understanding" (should be "understand")
        - "to managing" (should be "manage")
        """
        errors = []
        checked_tokens = set()  # Avoid double-penalizing same token
        
        modal_verbs = {"can", "could", "will", "would", "shall", "should", "may", "might", "must"}
        
        tokens = [t for t in doc if not t.is_punct and not t.is_space]
        
        for i, token in enumerate(tokens):
            # Skip if already checked
            if token.i in checked_tokens:
                continue
            
            # RULE 1: "be" + verb must be VBG (continuous/progressive form)
            if token.lemma_ == "be" and token.pos_ == "AUX":
                # Look for verb children or next verb
                verb_children = [child for child in token.children if child.pos_ == "VERB"]
                
                for verb in verb_children:
                    if verb.tag_ not in ["VBG", "VBN"]:  # Not gerund or past participle
                        # Check if it's actually an error (not base form after "to be")
                        if verb.dep_ in ["xcomp", "advcl", "ccomp"]:
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{token.text} {verb.text}",
                                "suggestion": f"After '{token.text}', use the -ing form: '{token.text} {verb.lemma_}ing'",
                                "severity": "medium"
                            })
                            checked_tokens.add(verb.i)
                
                # Check for adjectival complement or attribute that's actually a verb (spaCy parse error)
                # Example: "I am talk" - spaCy parses "talk" as ADJ (acomp)
                # Example: "He was sleep" - spaCy parses "sleep" as NOUN (attr)
                suspicious_children = [child for child in token.children if child.dep_ in ["acomp", "attr"]]
                for child in suspicious_children:
                    # Only check cases where spaCy misclassified a verb as ADJ or NOUN
                    # Skip genuine adjectives (was happy, were correct)
                    
                    # For ADJ: check if it's in known verb list
                    if child.pos_ == "ADJ":
                        is_known_verb = child.lemma_.lower() in ["talk", "walk", "run", "go", "come", "sleep", "work", "play", "study"]
                        if is_known_verb:
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{token.text} {child.text}",
                                "suggestion": f"After '{token.text}', use the -ing form: '{token.text} {child.text}ing'",
                                "severity": "medium"
                            })
                            checked_tokens.add(child.i)
                        continue
                    
                    # For NOUN: check if it could be a verb
                    if child.pos_ == "NOUN":
                        test_doc = self.nlp(f"I {child.text}")
                        test_token = test_doc[1]
                        is_verb = test_token.pos_ == "VERB"
                        
                        is_known_verb = child.lemma_.lower() in ["talk", "walk", "run", "go", "come", "make", "take", "give", "get", "sleep", "eat", "drink", "work", "play", "study", "sit", "stand", "wait", "move", "jump"]
                        
                        if is_verb or is_known_verb:
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{token.text} {child.text}",
                                "suggestion": f"After '{token.text}', use the -ing form: '{token.text} {child.text}ing'",
                                "severity": "medium"
                            })
                            checked_tokens.add(child.i)
                
                # Also check next verb in sequence
                if i < len(tokens) - 1:
                    next_token = tokens[i + 1]
                    if next_token.pos_ == "VERB" and next_token.tag_ == "VB":
                        # "am talk" pattern
                        errors.append({
                            "type": "verb_construction",
                            "context": f"{token.text} {next_token.text}",
                            "suggestion": f"After '{token.text}', use the -ing form: '{token.text} {next_token.text}ing'",
                            "severity": "medium"
                        })
                        checked_tokens.add(next_token.i)
            
            # RULE 2: Modal verb + base form (VB)
            if token.lemma_.lower() in modal_verbs:
                # Find dependent verb
                verb_children = [child for child in token.children if child.pos_ == "VERB"]
                
                for verb in verb_children:
                    # Check if it's truly base form
                    is_base_form = (verb.tag_ == "VB")
                    # Workaround for spaCy misclassification: check for obvious non-base forms
                    if is_base_form:
                        text = verb.text.lower()
                        # If word ends in -ing, it's gerund not base
                        if text.endswith("ing") and len(text) > 4:
                            is_base_form = False
                        # If ends in -ed and longer than 4 chars, likely past tense unless it's a known exception
                        elif len(text) > 4 and text.endswith("ed") and text not in ["understand", "withstand", "misunderstand", "embed"]:
                            is_base_form = False
                    
                    if not is_base_form:  # Not base form
                        # Get proper base form suggestion
                        base_suggestion = verb.lemma_ if verb.lemma_ != verb.text else verb.text.rstrip("ed").rstrip("ing")
                        if not base_suggestion or len(base_suggestion) < 2:
                            base_suggestion = verb.text  # fallback
                        
                        errors.append({
                            "type": "verb_construction",
                            "context": f"{token.text} {verb.text}",
                            "suggestion": f"After modal '{token.text}', use base form: '{token.text} {base_suggestion}'",
                            "severity": "medium"
                        })
                        checked_tokens.add(verb.i)
                
                # Check next token in sequence
                if i < len(tokens) - 1:
                    next_token = tokens[i + 1]
                    if next_token.pos_ == "VERB":
                        is_base_form = (next_token.tag_ == "VB")
                        if is_base_form:
                            text = next_token.text.lower()
                            if text.endswith("ing") and len(text) > 4:
                                is_base_form = False
                            elif len(text) > 4 and text.endswith("ed") and text not in ["understand", "withstand", "misunderstand", "embed"]:
                                is_base_form = False
                        
                        if not is_base_form:
                            base_suggestion = next_token.lemma_ if next_token.lemma_ != next_token.text else next_token.text.rstrip("ed").rstrip("ing")
                            if not base_suggestion or len(base_suggestion) < 2:
                                base_suggestion = next_token.text
                            
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{token.text} {next_token.text}",
                                "suggestion": f"After modal '{token.text}', use base form: '{token.text} {base_suggestion}'",
                                "severity": "medium"
                            })
                            checked_tokens.add(next_token.i)
            
            # RULE 3: do/does/did + base form (VB)
            if token.lemma_ == "do" and token.pos_ == "AUX":
                # Find dependent verb
                verb_children = [child for child in token.children if child.pos_ == "VERB"]
                
                for verb in verb_children:
                    if verb.tag_ != "VB":  # Not base form
                        errors.append({
                            "type": "verb_construction",
                            "context": f"{token.text} not {verb.text}",
                            "suggestion": f"After '{token.text}', use base form: '{token.text} not {verb.lemma_}'",
                            "severity": "medium"
                        })
                        checked_tokens.add(verb.i)
                
                # Check for "does not VBG" pattern
                if i < len(tokens) - 2:
                    if tokens[i + 1].text.lower() == "not" and tokens[i + 2].pos_ == "VERB":
                        next_verb = tokens[i + 2]
                        if next_verb.tag_ != "VB":
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{token.text} not {next_verb.text}",
                                "suggestion": f"After '{token.text} not', use base form: '{token.text} not {next_verb.lemma_}'",
                                "severity": "medium"
                            })
                            checked_tokens.add(next_verb.i)
            
            # RULE 4: to-infinitive (TO + VB)
            # "to" can be tagged as PART/TO (infinitive marker) or ADP/IN (preposition)
            if (token.tag_ == "TO" and token.pos_ == "PART") or (token.text.lower() == "to" and token.pos_ == "ADP"):
                # Check next token
                if i < len(tokens) - 1:
                    next_token = tokens[i + 1]
                    if next_token.pos_ == "VERB" and next_token.tag_ != "VB":
                        # Make sure it's not a valid gerund after preposition "to"
                        # (e.g., "I look forward to seeing you" is correct)
                        # Check if the verb before "to" suggests infinitive context
                        prev_verbs = [t for t in tokens[:i] if t.pos_ == "VERB"]
                        expects_infinitive = False
                        if prev_verbs:
                            last_verb = prev_verbs[-1].lemma_.lower()
                            # Verbs that typically take infinitives
                            if last_verb in ["want", "need", "try", "plan", "like", "love", "hate", "decide", "hope", "expect", "prefer", "seem", "appear"]:
                                expects_infinitive = True
                        
                        if expects_infinitive or token.pos_ == "PART":
                            errors.append({
                                "type": "verb_construction",
                                "context": f"to {next_token.text}",
                                "suggestion": f"After 'to', use base form: 'to {next_token.lemma_}'",
                                "severity": "medium"
                            })
                            checked_tokens.add(next_token.i)
            
            # RULE 5: Third-person singular present tense (he/she/it + VBZ, not VB/VBP)
            if token.pos_ == "VERB" and token.dep_ == "ROOT":
                subjects = [child for child in token.children if child.dep_ in ["nsubj", "nsubjpass"]]
                
                for subj in subjects:
                    # Check if subject is 3rd person singular
                    is_third_singular = False
                    
                    # Pronouns: he, she, it
                    if subj.text.lower() in ["he", "she", "it"]:
                        is_third_singular = True
                    # Singular nouns (NN, NNP)
                    elif subj.tag_ in ["NN", "NNP"]:
                        is_third_singular = True
                    
                    # If 3rd person singular and wrong verb form = error
                    # VB = base form, VBP = non-3rd person present (I/you/we/they have)
                    # Should be VBZ (has, runs, walks, etc.)
                    if is_third_singular and token.tag_ in ["VB", "VBP"] and token.lemma_ != "be":
                        # Check if it's present tense context (not after modal/auxiliary)
                        # Check both ancestors (if verb is dependent) and children (if verb is ROOT with aux child)
                        has_modal_ancestor = any(anc.lemma_.lower() in modal_verbs for anc in token.ancestors)
                        has_aux_ancestor = any(anc.pos_ == "AUX" for anc in token.ancestors)
                        has_modal_child = any(child.lemma_.lower() in modal_verbs for child in token.children)
                        has_aux_child = any(child.pos_ == "AUX" for child in token.children)
                        
                        has_modal_or_aux = has_modal_ancestor or has_aux_ancestor or has_modal_child or has_aux_child
                        
                        if not has_modal_or_aux and token.i not in checked_tokens:
                            # Get proper form
                            correct_form = token.text + "s" if not token.text.endswith("s") else token.text
                            if token.lemma_ == "have":
                                correct_form = "has"
                            
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{subj.text} {token.text}",
                                "suggestion": f"Third-person singular requires -s: '{subj.text} {correct_form}'",
                                "severity": "medium"
                            })
                            checked_tokens.add(token.i)
            
            # RULE 6: was/were agreement
            if token.lemma_ == "be" and token.tag_ in ["VBD", "VBN"] and token.pos_ == "AUX":  # Past tense "be"
                subjects = [child for child in token.children if child.dep_ in ["nsubj", "nsubjpass"]]
                
                # Also check if "be" is auxiliary to a verb (was/were + VBG)
                if not subjects:
                    # Look at the parent verb
                    parent = token.head
                    if parent.pos_ == "VERB":
                        subjects = [child for child in parent.children if child.dep_ in ["nsubj", "nsubjpass"]]
                
                for subj in subjects:
                    # "was" with plural subject OR "you"
                    if token.text.lower() == "was":
                        # Plural pronouns: they, we, you (you always takes "were")
                        if subj.text.lower() in ["they", "we", "you"]:
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{subj.text} {token.text}",
                                "suggestion": f"'{subj.text}' requires 'were': '{subj.text} were'",
                                "severity": "medium"
                            })
                            checked_tokens.add(token.i)
                        # Plural nouns (NNS, NNPS)
                        elif subj.tag_ in ["NNS", "NNPS"] and subj.text.lower() not in ["i"]:
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{subj.text} {token.text}",
                                "suggestion": f"Plural subject requires 'were': '{subj.text} were'",
                                "severity": "medium"
                            })
                            checked_tokens.add(token.i)
                    
                    # "were" with singular subject (except "you")
                    # Only check nouns, not pronouns (since "you were" is always correct)
                    elif token.text.lower() == "were" and subj.tag_ in ["NN", "NNP"]:
                        if subj.pos_ == "NOUN":  # Only flag nouns, not pronouns
                            errors.append({
                                "type": "verb_construction",
                                "context": f"{subj.text} {token.text}",
                                "suggestion": f"Singular subject requires 'was': '{subj.text} was'",
                                "severity": "medium"
                            })
                            checked_tokens.add(token.i)
        
        return errors
    
    def _check_articles_contextual(self, doc) -> List[Dict]:
        """
        Check article usage with refined linguistic context
        Only flag REAL errors - filters out uncountable nouns and prepositional objects
        
        Article errors flagged ONLY when ALL conditions are true:
        - Noun is singular (NN tag)
        - Noun is countable
        - Noun is NOT abstract/uncountable
        - Noun is NOT object of preposition (pobj)
        - Noun is NOT part of compound phrase
        - No determiner present
        """
        errors = []
        
        for token in doc:
            # Condition 1: Must be singular noun
            if token.pos_ != "NOUN" or token.tag_ != "NN":
                continue
            
            # Condition 2: Skip if uncountable noun
            if token.lemma_.lower() in self.uncountable_nouns:
                continue
            
            # Condition 3: Skip if abstract or mass noun
            if self._is_abstract_noun(token) or self._is_mass_noun(token):
                continue
            
            # Condition 4: Skip if object of preposition (pobj)
            # This catches cases like "cost of action", "wait for hesitation"
            if token.dep_ == "pobj":
                continue
            
            # Condition 5: Skip if it's part of a compound or proper noun phrase
            if self._is_compound_or_proper(token):
                continue
            
            # Condition 6: Skip if it's part of a fixed expression
            if self._is_fixed_expression(token):
                continue
            
            # Condition 7: Skip if used in rhetorical repetition
            if self._is_rhetorical_usage(token):
                continue
            
            # Condition 8: Skip if used generically in plural-like context
            if self._is_generic_usage(token):
                continue
            
            # Check if it has a determiner
            has_determiner = any(child.dep_ == "det" for child in token.children)
            has_possessive = any(child.dep_ == "poss" for child in token.children)
            
            # Also check if preceded by determiner in linear order
            if token.i > 0:
                prev_token = doc[token.i - 1]
                if prev_token.pos_ in ["DET", "PRON"] or prev_token.dep_ == "det":
                    has_determiner = True
            
            # Only flag if it's a clear countable noun without determiner
            if not has_determiner and not has_possessive:
                # Final check: is it truly countable and requires article?
                if self._requires_article(token):
                    errors.append({
                        "type": "missing_article",
                        "word": token.text,
                        "context": doc[max(0, token.i-2):min(len(doc), token.i+3)].text,
                        "suggestion": f"Consider adding an article before '{token.text}'",
                        "severity": "medium"
                    })
        
        return errors
    
    def _is_abstract_noun(self, token) -> bool:
        """Check if noun is abstract (doesn't need article)"""
        lemma = token.lemma_.lower()
        return (lemma in self.abstract_nouns or 
                lemma in self.mass_nouns or 
                lemma in self.uncountable_nouns)
    
    def _is_mass_noun(self, token) -> bool:
        """Check if noun is mass/uncountable"""
        return token.lemma_.lower() in self.mass_nouns
    
    def _requires_article(self, token) -> bool:
        """
        Determine if a singular noun requires an article
        Returns True only for clear countable nouns that need articles
        """
        lemma = token.lemma_.lower()
        
        # Double-check: uncountable nouns don't need articles
        if lemma in self.uncountable_nouns:
            return False
        
        # Abstract and mass nouns don't need articles
        if lemma in self.abstract_nouns or lemma in self.mass_nouns:
            return False
        
        # Check if the word appears in plural form anywhere (indicates countable)
        doc = token.doc
        has_plural = any(t.lemma_.lower() == lemma and t.tag_ == "NNS" for t in doc)
        
        # If it has a plural form, it's countable and may need article
        if has_plural:
            return True
        
        # Common countable nouns that clearly need articles
        clear_countable = {
            'teacher', 'student', 'car', 'house', 'book', 'phone',
            'computer', 'table', 'chair', 'person', 'idea', 'solution',
            'problem', 'question', 'answer', 'example', 'opportunity',
            'challenge', 'task', 'goal', 'plan', 'strategy', 'method',
            'approach', 'process', 'system', 'model', 'framework',
            'tool', 'resource', 'asset', 'skill', 'ability', 'talent',
            'job', 'career', 'profession', 'role', 'position', 'title',
            'company', 'organization', 'team', 'group', 'community',
            'country', 'city', 'state', 'nation', 'region', 'area'
        }
        
        if lemma in clear_countable:
            return True
        
        # Default: be conservative, don't flag unless we're certain
        return False
    
    def _is_generic_usage(self, token) -> bool:
        """
        Check if noun is used generically (without article by design)
        Examples: "Man is mortal", "Time waits for no one"
        """
        # Check if subject of a universal/generic statement
        if token.dep_ in ["nsubj", "nsubjpass"]:
            # Get the verb
            head = token.head
            if head.pos_ == "VERB":
                # Check for generic/universal verb patterns
                generic_verbs = {'is', 'are', 'means', 'represents', 'symbolizes', 
                               'requires', 'demands', 'needs', 'takes', 'waits'}
                if head.lemma_.lower() in generic_verbs:
                    return True
        
        return False
    
    def _is_countable(self, token) -> bool:
        """
        Determine if a noun is countable
        This is a heuristic - real implementation would use wordnet or similar
        """
        # If it has a plural form in the document or can be pluralized, it's countable
        lemma = token.lemma_.lower()
        
        # Check if the word appears in plural form anywhere
        doc = token.doc
        has_plural = any(t.lemma_.lower() == lemma and t.tag_ == "NNS" for t in doc)
        
        # Abstract and mass nouns are not countable
        if self._is_abstract_noun(token) or self._is_mass_noun(token):
            return False
        
        # Most other singular nouns are countable
        return True
    
    def _is_compound_or_proper(self, token) -> bool:
        """Check if noun is part of compound or proper noun phrase"""
        # Check if it's a proper noun
        if token.tag_ in ["NNP", "NNPS"]:
            return True
        
        # Check if it's part of a compound
        if any(child.dep_ == "compound" for child in token.children):
            return True
        
        if token.dep_ == "compound":
            return True
        
        return False
    
    def _is_fixed_expression(self, token) -> bool:
        """Check if noun is part of a fixed expression like 'home to', 'backbone of'"""
        doc = token.doc
        
        # Get surrounding context (2 words before and after)
        start = max(0, token.i - 2)
        end = min(len(doc), token.i + 3)
        context = doc[start:end].text.lower()
        
        # Check if any fixed expression appears in context
        for expr in self.fixed_expressions:
            if expr in context:
                return True
        
        return False
    
    def _is_rhetorical_usage(self, token) -> bool:
        """
        Check if noun is used in rhetorical repetition
        (e.g., "Freedom means freedom for all")
        """
        doc = token.doc
        lemma = token.lemma_.lower()
        
        # Count occurrences of this lemma
        occurrences = [t for t in doc if t.lemma_.lower() == lemma and t.pos_ == "NOUN"]
        
        # If used multiple times in short text, likely rhetorical
        if len(occurrences) > 2 and len(doc) < 100:
            return True
        
        # Check for anaphora (sentence-initial repetition)
        for sent in doc.sents:
            sent_tokens = list(sent)
            if len(sent_tokens) > 2 and sent_tokens[0].lemma_.lower() == lemma:
                # Check if next sentence also starts with same word
                return True
        
        return False
    
    def _check_prepositions(self, doc) -> List[Dict]:
        """
        Check for common preposition errors
        This is conservative - only flags clear mistakes
        """
        errors = []
        
        # Common preposition confusions
        preposition_rules = {
            "different": "from",  # not "than"
            "listen": "to",       # not "at"
            "arrive": "at",       # not "to" (for places)
        }
        
        for token in doc:
            if token.lemma_ in preposition_rules:
                # Find if followed by preposition
                prep_children = [child for child in token.children if child.pos_ == "ADP"]
                for prep in prep_children:
                    expected = preposition_rules[token.lemma_]
                    if prep.text.lower() != expected:
                        errors.append({
                            "type": "preposition_error",
                            "word": f"{token.text} {prep.text}",
                            "suggestion": f"Use '{token.text} {expected}' instead of '{token.text} {prep.text}'",
                            "severity": "medium"
                        })
        
        return errors
    
    def _check_pronoun_agreement(self, doc) -> List[Dict]:
        """
        Check pronoun-antecedent agreement
        Conservative approach to avoid false positives
        """
        errors = []
        
        for token in doc:
            if token.pos_ == "PRON" and token.dep_ == "nsubj":
                # Check if pronoun agrees with verb
                if token.head.pos_ == "VERB":
                    verb = token.head
                    
                    # Basic agreement checks
                    if token.text.lower() in ["he", "she", "it"] and verb.tag_ == "VBP":
                        errors.append({
                            "type": "pronoun_verb_agreement",
                            "pronoun": token.text,
                            "verb": verb.text,
                            "suggestion": f"'{token.text}' requires a singular verb form",
                            "severity": "high"
                        })
                    
                    elif token.text.lower() in ["they", "we"] and verb.tag_ == "VBZ":
                        errors.append({
                            "type": "pronoun_verb_agreement",
                            "pronoun": token.text,
                            "verb": verb.text,
                            "suggestion": f"'{token.text}' requires a plural verb form",
                            "severity": "high"
                        })
        
        return errors
